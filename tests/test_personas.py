"""Acceptance tests from simulated user testing (docs/user_testing.md, docs/improvement_plan.md).
Replays the seven stakeholder scenarios and checks what each person's results must show.
Phase 1: checklist by stage, Must > Should > Optional, buyer procurement steps, timing words, notes.
Phase 2: "Copy link to these answers" reopens the same results in a fresh browser (no agency or email in the
link); an unrecognised answer in a link is reset with a note; source links say "see page N" or "see section".
Phase 3: "What this means for you" holds at most 5 quotes, each a provision's exact text (checked against data.json);
the default PDF is short (under 8,000 characters) and the "Include every rule" option adds the full wording.
Needs the site served on localhost:8765.
"""
import asyncio, json, os, sys
from playwright.async_api import async_playwright

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
D = json.load(open(os.path.join(ROOT, "site", "data.json"), encoding="utf-8"))
STEP = {r["title"]: r for r in D if r["k"] == "step"}
PROV = set()
def _walk(o):
    if isinstance(o, dict):
        if "id" in o and "x" in o and "pg" in o: PROV.add(o["x"])
        for v in o.values(): _walk(v)
    elif isinstance(o, list):
        for v in o: _walk(v)
_walk(D)
SHORT_MAX = 8000
STAGE_ORDER = ["Before you choose or start using a tool", "Before you buy", "Before you enter personal or sensitive information",
               "While building or piloting", "If something goes wrong"]
RANK = {"must": 0, "must_not": 0, "should": 1, "should_not": 1, "may": 2, "informational": 3}
PROCUREMENT = {"Consult the GTA Office of AI before a GenAI contract", "Submit AI tools to GTA for review before procurement",
               "Submit a Business Solutions Review (BSR) request before procurement"}
G, O = "Generative AI that writes", "Other AI that predicts"
SCENARIOS = {
    "cio":         ([G, ["members of the public interact"], "Yes, in something more official", "Both buying and building", "Yes", "No"], {"buyer": True}),
    "pm":          ([G, ["used only by state staff"], "No, it only helped", "Yes, building", ".ns", "No"], {}),
    "case_worker": ([G, ["Summarizing or drafting internal"], "No, it only helped", "No, I only use", "Yes", "Yes"], {}),
    "comms":       ([G, ["Writing for the public", "Generating images"], "Yes, in something more official", "No, I only use", "No, only publicly", "No"], {}),
    # Other AI: only PS-23-001 and SS-23-002 procurement steps apply (SS-25-001 is GenAI-only), and no personal-email note
    "procurement": ([O, "Yes, buying", "Yes"], {"buyer": True, "min_steps": 2, "no_note": True}),
    "hr":          ([G, ["Analyzing data"], "No, it only helped", "No, I only use", "Yes", "Yes"], {}),
    "developer":   ([G, ["Writing, reviewing"], "No, it only helped", "No, I only use", "No, only publicly", "No"], {"first_not_optional": True}),
}


async def main():
    ok = True
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get("CHROME_PATH", "/usr/bin/google-chrome"), args=["--no-sandbox"])
        for name, (clicks, want) in SCENARIOS.items():
            pg = await b.new_page(viewport={"width": 1280, "height": 900}); errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            await pg.add_init_script("window.print=()=>{}")
            await pg.goto("http://localhost:8765/index.html"); await pg.fill("#agency", "Persona agency"); await pg.click("#start"); await pg.wait_for_selector(".opt")
            for c in clicks:
                if isinstance(c, list):
                    for t in c: await pg.locator(".opts.multi .opt", has_text=t).first.click()
                    await pg.get_by_role("button", name="Continue", exact=True).click()
                elif c == ".ns":
                    await pg.locator(".opt.ns").first.click(); await pg.get_by_role("button", name="Continue", exact=True).click()
                else:
                    await pg.locator(".opt", has_text=c).first.click()
            await pg.wait_for_selector(".closing")
            data = await pg.evaluate("""()=>[...document.querySelectorAll('.stage')].map(st=>({stage:st.querySelector('.stagehd').textContent,
                steps:[...st.querySelectorAll('.checklist .step')].map(a=>({title:a.querySelector('.sthead h4').textContent,
                  tags:[...a.querySelectorAll('.sttags .tag')].map(t=>t.textContent),when:(a.querySelector('.when')||{}).textContent||''})),
                notes:st.querySelectorAll('.stepnote').length}))""")
            bad = []
            stages = [g["stage"] for g in data]
            if stages != sorted(stages, key=STAGE_ORDER.index): bad.append(f"stage order {stages}")
            steps = [s for g in data for s in g["steps"]]
            for g in data:
                ranks = [RANK[STEP[s["title"]]["prov"]["mod"]] for s in g["steps"]]
                if ranks != sorted(ranks): bad.append(f"{g['stage']}: not Must > Should > Optional")
            for s in steps:
                rec = STEP[s["title"]]
                if (rec["prov"]["mod"] == "may") != ("Optional" in s["tags"]): bad.append(f"optional tag: {s['title']}")
                want_when = f"When: “{rec['timing']}”" if rec.get("timing") else ""
                if s["when"] != want_when: bad.append(f"timing on {s['title']}: {s['when']!r}")
                if rec.get("as_note"): bad.append(f"note shown as a step: {s['title']}")
            titles = {s["title"] for s in steps}
            if want.get("buyer"):
                proc = [s for s in steps if s["title"] in PROCUREMENT]
                if not proc: bad.append("buyer has no procurement steps")
                if any("Usually your agency’s step" not in s["tags"] for s in proc): bad.append("procurement step missing agency label")
            elif titles & PROCUREMENT: bad.append("non-buyer got procurement steps")
            if len(steps) < want.get("min_steps", 1): bad.append(f"only {len(steps)} checklist steps")
            if want.get("first_not_optional") and steps and "Optional" in steps[0]["tags"]: bad.append("first step is optional")
            has_note = any(g["notes"] for g in data)
            if has_note == bool(want.get("no_note")): bad.append("personal-email note " + ("shown for other AI" if has_note else "missing"))
            # ---- Phase 3: bottom line quotes verbatim; short PDF by default, full on request
            await pg.click("#tab-summary")
            bl = await pg.locator(".bottom .bl blockquote").all_text_contents()
            n_signs = await pg.locator(".stopban .sreason").count()
            if len(bl) > 5: bad.append(f"{len(bl)} bottom-line quotes")
            if await pg.locator(".bottom .blrow[open]").count(): bad.append("bottom-line rows should start closed")
            if not bl and not n_signs and "beyond the everyday ones" not in await pg.inner_text(".bottom"): bad.append("no bottom line and no 'nothing added' text")
            sign_q = await pg.locator(".stopban blockquote").all_text_contents()
            if set(bl) & set(sign_q): bad.append("bottom line repeats a sign's rule")
            await pg.click("#tab-steps")
            if await pg.locator(".toolstep #gorules").count() != 1: bad.append("no tool step linking to All rules")
            opened = await pg.locator(".checklist .step .stx[aria-expanded=true]").count()
            if steps and opened != 1: bad.append(f"{opened} steps open, want only the first")
            bad += [f"bottom-line quote not verbatim: {q[:50]}" for q in bl if q not in PROV]
            await pg.click("#pdfbtn"); short = await pg.inner_text("#report"); await pg.evaluate("window.dispatchEvent(new Event('afterprint'))")
            if len(short) > SHORT_MAX: bad.append(f"short PDF {len(short)} chars")
            if "What this means for you" not in short or "Applies to every use" in short: bad.append("short PDF contents")
            if await pg.get_attribute("#pdfopts", "open") is None: await pg.locator("#pdfopts summary").click()
            await pg.check("#fullpdf"); await pg.click("#pdfbtn"); full = await pg.inner_text("#report"); await pg.evaluate("window.dispatchEvent(new Event('afterprint'))")
            if "Applies to every use" not in full or len(full) <= len(short): bad.append("full PDF missing the full wording")
            await pg.uncheck("#fullpdf")
            # ---- Phase 2: share link round trip in a fresh browser context
            async def snap(q):
                await q.click("#tab-summary"); sg = await q.locator(".stopban .sreason").all_text_contents()
                await q.click("#tab-steps")
                d = await q.evaluate("""()=>({total:document.querySelector('#obltotal').textContent,
                  steps:[...document.querySelectorAll('.checklist .step .sthead h4')].map(e=>e.textContent)})""")
                d["signs"] = sg; return d
            before = await snap(pg)
            await pg.click("#sharebtn"); link = await pg.input_value("#sharelink")
            if "#" not in link or "a=" not in link: bad.append(f"bad link {link}")
            if "Persona" in link or "@" in link or "agency" in link.lower(): bad.append("link carries agency or email")
            ctx = await b.new_context(viewport={"width": 1280, "height": 900}); p2 = await ctx.new_page()
            p2.on("pageerror", lambda e: errs.append(str(e)))
            await p2.goto(link)
            if not await p2.locator("#intro .confirm, .intro .confirm").count() and "includes someone" not in await p2.inner_text("body"): bad.append("title screen lacks shared-answers note")
            await p2.fill("#agency", "Other agency"); await p2.click("#start"); await p2.wait_for_selector(".closing")
            after = await snap(p2)
            if after != before: bad.append(f"round trip differs {before} vs {after}")
            if "a=" in p2.url: bad.append("answers left in the address")
            await ctx.close()
            good = not bad and not errs
            ok &= good
            print(f"{name}: {len(steps)} steps in {len(stages)} stages | {len(bl)} quotes | PDF {len(short)}/{len(full)} chars | first: {steps[0]['title'] if steps else '-'} | {'PASS' if good else 'FAIL'} {bad} {errs}")
            await pg.close()
        # ---- Phase 2: a link with an unknown answer is reset with a note; source links name a page or section
        pg = await b.new_page(viewport={"width": 1280, "height": 900}); errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto("http://localhost:8765/index.html#a=TYPE.generative~TASK.coding+retired_task~ROLE.use_only~PRODUCT.none~DATA.no~DECISION.no&v=2020-01-01")
        await pg.fill("#agency", "Persona agency"); await pg.click("#start"); await pg.wait_for_selector(".closing")
        body = await pg.inner_text("#main")
        note = "older version" in body and "some answers were reset" in body
        await pg.get_by_role("tab", name="All rules").click()
        texts = await pg.locator("#main a.srcl").all_text_contents()
        cite = bool(texts) and all("see page" in t or "see section" in t for t in texts)
        good = note and cite and not errs; ok &= good
        print(f"old link note {note} | {len(texts)} source links name a page or section {cite} | {'PASS' if good else 'FAIL'} {errs}")
        await b.close()
    print("ALL PASS" if ok else "FAILED")
    sys.exit(0 if ok else 1)

asyncio.run(main())
