# Completed tasks

## 2026-11-26: Project audit
- [x] Rebuilt all 5 pipeline steps; confirmed a byte-for-byte match with the committed data (no diff)
- [x] Ran all 7 browser test suites and the accessibility audit; all pass
- [x] Profiled the corpus: 537 provisions, modality cross-tab, tiering, conflicts, open questions and unresolved references
- [x] Simulated the guardrail score and stop sign over all 6,016 answer paths and every single task
- [x] Reviewed the UI at desktop and mobile widths
- [x] Wrote [AUDIT.md](AUDIT.md) and turned its recommendations into phases in [tasks.md](tasks.md)

## 2026-11-26: Setup
- [x] Created `CLAUDE.md` (commands, pipeline architecture, content rules)

## 2026-11-26: Phase 1 — guardrails and signs
Decisions (user-approved): the proposed post values; levels Baseline rules only / Light / Standard / Extra; add an amber Check first sign; keep the decisions trigger red but reword it. Check first fires for buying other AI only: no provision requires a review before building it.
- [x] Replaced the points score (provision counts × weights) with risk factors from the answers: personal data 2, decision about a person 2, public-facing 1, buying or building 1, official document 1, legal analysis or meeting note-taking 1; Not sure counts as yes
- [x] Each factor quotes its provision, with a separate provision for the other-AI branch where one applies (other AI + personal data now shows 2 posts, not 0)
- [x] New levels: Baseline rules only (0), Light (1–2), Standard (3–4), Extra (5+); road posts equal the post count, up to 5 pairs
- [x] Neutral-to-amber palette instead of green; reasons list now shown on mobile
- [x] Reworded the decisions stop: "May be prohibited: decisions about people (the documents disagree)"
- [x] Added an amber Check first sign and banner: other-AI buying (PS-23-001 POLICY-1), other-AI personal data (SS-23-002 6-2)
- [x] Moved the factors and signs from `site/index.html` into `scripts/gen_site.py` (`factor`/`sign` records; build asserts provisions exist and generative-only documents stay on the generative branch)
- [x] Rewrote `tests/test_score.py`: independent calculation over 53,656 routes (0 mismatches), with a check that every quoted provision is shown on its route, plus 11 page routes
- [x] Full suite passes: test_decisions, test_employee, test_steps, test_v2, test_views, test_multi, test_score; accessibility audit reports no contrast, target-size or reflow issues
- [x] Updated README, CONTRIBUTING and CLAUDE.md

## 2026-11-26: Phase 2 — provenance and currency
Decisions: you will upload the PDFs; PDF download links for the 2025 documents; header shows the build date, and each citation shows its own document dates.
- [x] `scripts/verify_sources.py`: checks every excerpt and lead-in word for word against `data/source_text/<doc_id>.txt`, ignoring only print headers and footers, line breaks and hyphen line breaks. SS-23-002: all 146 excerpts and lead-ins match
- [x] Added `source_url` for SS-25-001, GS-25-001 and GS-25-002 (found by web search), with a `source_url_note` saying they need confirming
- [x] Citations show each document's effective date and, where known, the capture date of the copy used; the header now says "Page built"
- [x] `docs/questions_for_gta.md`: supersession, PS-23-001 currency, links, guardrail values, sign wording, modal readings

## 2026-11-26: Phase 3 — modal taxonomy
Decisions: keep the 10 "Conditional" cells as Must and the 2 "Do not" commands as Must not, each with a recorded reason.
- [x] New `should_not` modality for "should not" / "should never" (6 provisions); a "Should not" pill and group on the page
- [x] `classification_basis` recorded on all 283 provisions whose modality is not the literal verb
- [x] Split the U_HUMAN and C_MEETINGS summaries by modality

## 2026-11-26: Phase 4 — engineering
- [x] GitHub Actions CI: rebuild + `git diff --exit-code`, source check, all browser tests, accessibility gate (simulated locally)
- [x] `encoding='utf-8'` on all 16 `open()` calls that lacked it
- [x] Pinned `playwright==1.65.2`
- [x] System fonts only; removed Google Fonts (no third-party requests)
- [x] Removed 16 fully overridden CSS declarations and the dead mobile ordering rules; 16 before/after screenshots are byte-identical

## 2026-11-26: Phase 5 — UX and accessibility
- [x] Renamed to "GTA AI Policy Check" (page title, heading, README)
- [x] Mobile: a collapsible "Your answers (N)" list with Change buttons at the top of the results
- [x] Results header: the count tiles are now readable by screen readers and in print; removed the sentence that repeated them
- [x] Review mode is labelled "for policy staff" everywhere
- [x] Quotations: the decorative opening mark is silent to screen readers, and the unbalanced closing mark is gone from the text
- [x] Stop / Check first announcement: already announced by the polite live region whenever it appears (no change needed)
- [x] Full suite and accessibility audit pass

## 2026-11-26: Source PDFs verified
- [x] Extracted the 7 uploaded PDFs (`data/Instruments_GTA Policies/`) into `data/source_text/`; the re-extracted SS-23-002 is identical to the existing text file
- [x] `verify_sources.py`: also searches other extractions of the same PDF (`SS-25-001.raw.txt`, which keeps table cells whole) and rejoins em dashes at line breaks
- [x] All 537 provisions in all 7 documents match their source word for word; a mutation test (one changed modal verb, one dropped comma) fails as expected
- [x] Removed `desktop.ini` (Google Drive folder settings) and ignored it
- [x] CI confirmed on GitHub: runs 1–6 (branch and main) all succeeded
- [x] Proof-of-concept screenshots: 9 images in docs/images/ (3200×1800, phone 1170×2532); README Screenshots section

## 2026-11-26: Demo hosting, title screen, backend plan
Decisions: details kept in the browser only; agency required, email optional; proof-of-concept notice and noindex; Azure for the backend.
- [x] `.github/workflows/pages.yml`: publishes `site/` to GitHub Pages from `main`
- [x] Title screen: proof-of-concept notice, agency (required) and work email (optional, format-checked), stored only in `localStorage` with guarded access; "Forget my details"; Start over returns to it; agency shown in Your answers; answers card hidden until the questions start
- [x] Header pill "Proof of concept · not an official GTA tool"; `noindex, nofollow`
- [x] `tests/test_intro.py` (15 checks, incl. no off-origin requests and blocked storage); all other tests updated to pass the title screen; title screen added to the accessibility audit, which caught and fixed a 320px reflow overflow
- [x] Screenshots regenerated, plus `00-title-screen.png`
- [x] `docs/backend_plan.md`: Azure plan (Static Web Apps, Functions, Azure SQL, Power BI), event model, schema, API, metrics, security, retention, testing, roadmap
- [x] Diagrams 10–15 (data pipeline, data at a glance, JSON anatomy, tech stack, current and planned architecture), generated from the data by docs/diagrams/; README Architecture and data section
- [x] 16-tech-stack-simple.png: plain-language, logo version for non-expert audiences (Simple Icons, CC0; trademark notice in docs/diagrams/icons/NOTICE.md)
- [x] Diagrams 10–16 reworked to show the proposed Georgia build (State's Microsoft Azure, GTA approval, Power BI insights), all marked PROPOSED; GitHub removed from the simplified stack; 14 renamed 14-architecture-georgia.png

## 2026-11-26: Live count restored as "Rules that apply to you"
Diagnosis: the live site worked as built, but Phase 1 replaced the rule count with risk-based posts that move only for six factors, so on many routes the panel sat at "0 posts" and felt broken.
- [x] New first card in the side panel: total rules that apply (must, must not, should, should not, may), "+N from your answers", a pulse when it changes (off with reduced motion), a segmented bar and legend by obligation, and a note of Notes and agency rules not counted
- [x] On results, a link opens the rules grouped by obligation; the live region announces the new total
- [x] Guardrail posts and stop / Check first signs unchanged
- [x] `tests/test_obligations.py` (added to CI): count and breakdown match the data after every answer on 4 routes; all 9 suites and the accessibility audit pass
- [x] Page screenshots 00–09 regenerated
- [x] Title screen simplified: one centred card (heading, one-line intro, agency, optional email, full-width Start, one privacy line); side panel and header description hidden until the questions start; whole form fits on a phone screen
- [x] README rewritten: status and live link up front, current features (title screen, rules count, guardrails, signs), proposed Georgia build with diagram index, quick start, script/test tables, image regeneration, project documents; every command output and link verified

## 2026-11-26: Start over, result links, rules count from 0
- [x] Start over clears answers and returns to the first question (agency kept; "Your agency → Change" returns to the title screen)
- [x] Every result page, including "It does not use AI", ends with a Start over button
- [x] Each row of the "Rules that apply to you" legend opens the results grouped by obligation at that section; agency rules get their own section so the counts match; an "answers so far" notice with "Continue the questions" when opened early
- [x] The count starts at 0 until the first answer, and the label reports each answer's change
- [x] Tests updated (test_obligations, test_intro); all 9 suites and the accessibility audit pass; screenshots regenerated

## 2026-12-04: Results checklist, PDF, panel and bar
Decisions: PDF via the browser's Save as PDF; one collapsed line per obligation; checklist ticks not saved.
- [x] Results open on Next steps, shown as a numbered checklist with tick boxes and "N of M done"
- [x] Download PDF: report with answers, summary (rules, guardrails, signs), next steps and every applicable rule with exact wording; print shows only the report (16 mm margins)
- [x] Side panel fixed on the right of wide screens and scrolls on its own
- [x] Guardrail dot slides to the value and changes colour by level (clearer grey → yellow → orange → burnt orange)
- [x] What applies: every obligation line collapsed to [pill] + bold requirement on one line; expand for exact wording
- [x] Removed the "+N" label from Rules that apply (count still pulses)
- [x] (Already on the branch) count starts at 0; Start over on every result page incl. "It does not use AI"
- [x] New tests/test_report.py (in CI); all 10 suites and the accessibility audit pass; screenshots regenerated

## 2026-12-04: Results layout and guardrail audit
- [x] Removed the three count tiles from the top of the results
- [x] What applies defaults to "Must / Should / May" (now the first option); its lines collapse to [pill] + bold exact wording, open for the citation
- [x] Guardrails moved to the top of the side panel, with a subtitle ("How much extra care your use needs")
- [x] Rewrote the explanation ("What guardrails mean"): what a guardrail is, how it differs from "Rules that apply to you", levels, and signs
- [x] Audit of guardrail levels over 53,655 routes, recorded in AUDIT.md §10; decision added to tasks.md
- [x] Tests updated (test_report, test_views, test_v2, test_multi); all 10 suites and the accessibility audit pass; screenshots regenerated

## 2026-12-04: Guardrail levels beneath signs (experiment, option 1)
- [x] When a stop or Check first sign shows, the level and posts appear beneath it (e.g. "Stop and check first" / "Extra · 7 posts"); the dot keeps the level's colour
- [x] Explanation updated; test_score checks the line under the sign; options 2 and 3 held in tasks.md
- [x] All 10 suites and the accessibility audit pass; screenshots regenerated
- [x] pages.yml: per-attempt artifact name, so re-running a failed deploy works (a re-run had failed with two 'github-pages' artifacts)

## 2026-12-04: "Who decides" only in review mode
- [x] Removed "Decides" / "Who decides" lines from step cards, the "Who makes the call" section and the agency decision rows from the regular view, and "Decides" from the PDF unless review mode is on
- [x] Steps with no named place still say "Where: the documents do not say."
- [x] test_employee checks the regular view has no decides wording; test_decisions confirms review mode still shows it; all suites and the accessibility audit pass
- [x] Simulated user testing across 9 stakeholders (docs/user_testing.md); recommendations added to tasks.md

## 2026-12-04: Improvement plan, Phase 1 (checklist that fits the person)
- [x] Each step has a stage and, where the documents state it, timing words (asserted verbatim in gen_site.py)
- [x] Checklist grouped by stage, then Must → Should → Optional; continuous numbering; "Optional" tags on May steps
- [x] Buyers get the procurement steps in their checklist, labelled "Usually your agency's step" (procurement officer: 0 → 2 steps for other AI, 3 for GenAI)
- [x] Personal-email exception shown as a quoted note, not a step; PDF next steps use the same order and stages
- [x] New tests/test_personas.py (7 scenarios, in CI); stage grouping recorded for GTA (questions_for_gta.md §6)
- [x] All 11 suites and the accessibility audit pass; rebuild reproducible; screenshots regenerated

## 2026-12-04: Improvement plan Phase 2 — share and cite
- [x] "Copy link to these answers" beside Download PDF: answers go in the address after `#` (`#a=TYPE.generative~TASK.coding+legal~…&v=<content date>`), works with `#review`; copies with the clipboard, with a read-only box and spoken status as the fallback
- [x] The link never holds the agency or email; opening it shows the title screen with a note that it carries someone's answers, then goes straight to the same results; the answers are then removed from the address
- [x] Links are checked against the question options; unknown values are reset with a note ("made with an older version of this tool, so some answers were reset"); Start over clears the link
- [x] Source links say "Open the GTA source (PDF), see page N" (2025 PDFs) or "Open the GTA source page, see section “…”" (web pages), on screen and in the PDF
- [x] `tests/test_personas.py`: share-link round trip in a fresh browser for all 7 scenarios (same rule count, signs and checklist; no agency or email in the link), an old-version link note, and page/section text on every source link
- [x] All 11 suites and the accessibility gate pass; screenshots, README and CLAUDE.md updated

## 2026-12-04: Improvement plan Phase 3 — bottom line and short PDF
- [x] "What this means for you" at the top of the results (both tabs): up to 5 exact quotes (sign provisions, then the first Must not, then the first Must from each topic the answers added; one per topic), each with its pill, citation and a "Show in What applies" link that opens and highlights the line
- [x] Selection rule recorded for GTA (docs/questions_for_gta.md §7)
- [x] Short PDF by default (answers, summary, the quotes, checklist by stage): 2,500–5,500 characters across the seven scenarios, down from 57,000–120,000; "Include every rule with exact wording" adds the full list
- [x] Tests: bottom-line quotes checked word for word against data.json, short PDF under 8,000 characters and full PDF complete (test_personas.py); short/full PDF and the highlight link (test_report.py)
- [x] All 11 suites and the accessibility gate pass; screenshots, README and CLAUDE.md updated

## 2026-12-04: Simplify the results page (Approach 3, docs/results_simplify_options.md)
- [x] Measured three versions (PR #2, before user testing, after Phases 1–3): the checklist had moved from 984 px to 1,935 px down the page (2,930 px on a phone) and the PII rule was shown 5 times
- [x] Results tabs: Summary, Next steps (default), All rules (renamed from What applies)
- [x] One-line sign strip above the tabs with "See why"; full sign wording, Not sure notes, What this means for you and the rule count moved to Summary
- [x] What this means for you: closed rows titled by topic, opening to the exact quote; rules behind a sign no longer repeated on screen
- [x] Checklist step 1 is the tool's own "Check your use against the rules that apply to you" (labelled "From this tool", no pill or citation), linking to All rules
- [x] GTA steps are one line with a "Details" button; the first GTA step starts open
- [x] PDF Options (the "Include every rule" box and help text) folded into one control
- [x] Checklist now starts at 634 px (phone 1,015 px); all 11 suites and the accessibility gate pass; tests, screenshots, README and CLAUDE.md updated

## 2026-12-04: Deployment and CI failures after the results redesign
- [x] CI's accessibility gate failed at 320 px: the three tab labels (with CI's wider fonts) forced the main column to 330 px. Fixed with tighter tabs on narrow screens, a tab bar that scrolls itself, and `min-width:0` on the main column; checked with wide fallback fonts
- [x] Pages deploys of `4cf1eb4` failed inside GitHub's Pages service ("Deployment failed, try again later") although the upload was normal (63 KB, one file). The previous deploy, with the same workflow, succeeded. `pages.yml` now waits 90 seconds and retries once with the same upload

## 2026-12-07: Label the tool as AI-built (SS-25-001 §1.2, GS-25-001 "How to Properly Cite")
- [x] README: "How this tool was made" (tool, company, dates, prompts/task summary, what the AI produced, reviewer, and what was not left to the AI)
- [x] Page: "About this tool" footer on every screen, and the same line in the PDF report
- [ ] Add the model and version where the `MODEL` comments mark it (README and site/index.html), and update the end date when work continues

## 2026-12-07: Footer tidy
- [x] Removed the "Triggered so far" box under each question (the side panel's live rule count already shows this)
- [x] Moved "Page built … Each source shows its own dates" from the header band to the "About this tool" footer

- [x] Footer now also holds a **Sources** list (7 documents: identifier, type, effective date, date captured, link), **Clear my details**, and the **Review details (for policy staff)** switch (moved from the bottom of Next steps). The last two show once you have started. The title-screen "Forget my details" button was renamed to "Clear my details"

## 2026-12-08: Light/dark toggle
- [x] "Dark mode" button in the header (`aria-pressed`), saved in this browser (try/catch), applied before paint; follows the system setting until chosen; hidden in print
- [x] test_intro.py covers the footer sources, review switch, footer Clear and the toggle; all 11 suites and the accessibility gate pass (0 failing states); screenshots, README and CLAUDE.md updated
