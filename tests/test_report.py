"""Results page: Next steps is the default tab and a checklist, and 'Download PDF' builds a print
report with the answers, next steps and everything that applies (exact wording included). The browser's
print window is stubbed; the page is then rendered as print. Needs the site served on localhost:8765.
Pass an output path to also save the PDF: python3 tests/test_report.py /tmp/report.pdf
"""
import asyncio, os, sys
from playwright.async_api import async_playwright

G = "Generative AI that writes"
results = []


def check(name, ok, detail=""):
    results.append(ok); print(f"{name}: {'PASS' if ok else 'FAIL'} {detail}")


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get("CHROME_PATH", "/usr/bin/google-chrome"), args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width": 1280, "height": 900}); errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.add_init_script("window.print=()=>{window.__printed=(window.__printed||0)+1}")
        await pg.goto("http://localhost:8765/index.html"); await pg.fill("#agency", "Department of Example"); await pg.click("#start"); await pg.wait_for_selector(".opt")
        await pg.locator(".opt", has_text=G).first.click()
        await pg.locator(".opts.multi .opt", has_text="Writing for the public").first.click(); await pg.get_by_role("button", name="Continue", exact=True).click()
        for c in ["Yes, in something more official", "Yes, building", "No, only publicly", "No"]:
            await pg.locator(".opt", has_text=c).first.click()
        await pg.wait_for_selector(".closing")

        check("Next steps is the default tab", await pg.get_attribute("#tab-steps", "aria-selected") == "true")
        boxes = pg.locator(".checklist input[type=checkbox]"); n = await boxes.count()
        await boxes.first.check()
        check("checklist ticks and counts", n > 0 and await pg.inner_text("#stepprog") == f"1 of {n} done"
              and await pg.locator(".el.step.done").count() == 1, f"{n} steps")
        check("step headings hold just the title", not (await pg.locator(".checklist h4").first.inner_text())[0].isdigit())

        n_bl = await pg.locator(".bottom .bl li").count()
        await pg.locator(".bottom .bl .link").first.click()
        check("'What this means for you' links open and highlight the line", n_bl > 0 and await pg.get_attribute("#tab-applies", "aria-selected") == "true"
              and await pg.locator("#main details.st.hl[open]").count() == 1, f"{n_bl} quotes")
        await pg.get_by_role("tab", name="What applies").click()
        check("Must / Should / May is the default grouping", await pg.get_attribute('.views button:has-text("Must / Should / May")', "aria-pressed") == "true")
        check("no count tiles", await pg.locator(".tiles").count() == 0)
        lines = pg.locator("#main details.st"); nl = await lines.count()
        closed = await pg.locator("#main details.st:not([open])").count()
        one_line = await pg.evaluate("(()=>{const s=document.querySelector('#main details.st>summary');const a=s.querySelector('.pill').getBoundingClientRect(),b=s.querySelector('.stsum').getBoundingClientRect();return Math.abs(a.top-b.top)<8})()")
        check("What applies lines start collapsed, pill and requirement on one line", nl > 0 and closed == nl and one_line, f"{nl} lines")
        await lines.first.locator("summary").click()
        check("expanding a line shows its source", await lines.first.locator("cite.chips").first.is_visible())

        await pg.get_by_role("tab", name="Next steps").click()
        await pg.click("#pdfbtn")
        short = await pg.inner_text("#report")
        check("default PDF is short: bottom line and checklist, no full rule list", "What this means for you" in short and "Request Conditional Approval" in short
              and "Applies to every use" not in short and len(short) < 8000, f"{len(short)} chars")
        await pg.evaluate("window.dispatchEvent(new Event('afterprint'))")
        await pg.check("#fullpdf"); await pg.click("#pdfbtn")
        check("Download PDF opens the print window", await pg.evaluate("window.__printed") == 2)
        rep = await pg.inner_text("#report") if await pg.locator("#report").count() else ""
        await pg.emulate_media(media="print")
        check("print shows only the report", await pg.locator("#report").is_visible() and not await pg.locator(".wrap").is_visible())
        want = ["Your answers", "Department of Example", "Writing for the public", "Summary", "rules apply to you", "What this means for you", "Next steps",
                "Request Conditional Approval", "What applies", "Because of your answers", "Applies to every use", "Proof of concept"]
        missing = [w for w in want if w not in rep]
        check("full report has answers, summary, next steps and what applies", not missing, f"missing {missing}")
        check("report quotes exact wording", await pg.locator("#report .src blockquote").count() > 50)
        if len(sys.argv) > 1:
            await pg.pdf(path=sys.argv[1], format="Letter", print_background=True)
            print("saved", sys.argv[1])
        await pg.emulate_media(media="screen")
        await pg.evaluate("window.dispatchEvent(new Event('afterprint'))")
        check("report removed after printing", await pg.locator("#report").count() == 0 and not await pg.evaluate("document.body.classList.contains('report')"))
        check("no page errors", not errs, str(errs))
        await b.close()
    print("ALL PASS" if all(results) else "FAILED")
    sys.exit(0 if all(results) else 1)

asyncio.run(main())
