# Tasks

From [AUDIT.md](AUDIT.md) (2026-11-26). Phases 1–5 are done; see [completed_tasks.md](completed_tasks.md). Items marked 🔏 need GTA policy-owner sign-off. They are collected in [docs/questions_for_gta.md](docs/questions_for_gta.md).

## Waiting on GTA (🔏, see docs/questions_for_gta.md)
- [ ] Which 2023 documents the 2025 documents replace, and whether PS-23-001 has a newer version
- [ ] Confirm the three 2025 document links (found by web search)
- [ ] Guardrail post values, level cut-offs and sign wording
- [ ] Scope of the "decisions about people" prohibition (SS-25-001-3.0-TABLE-15 vs GS-25-001-SAFE-9)
- [ ] Whether the 10 "Conditional" table cells are mandatory (currently read as Must)
- [ ] Whether the 2 "Do not" commands in GS-25-001 are Must not (currently yes)

## Optional
- [ ] Show the post count in the rail while a stop or Check first sign is showing (it is currently only in the reasons list and the meter's screen-reader text)
- [ ] Merge the remaining CSS "patch layer" blocks into the base rules. The 16 fully overridden declarations are already removed; what remains is a readability refactor with no visible effect

## Demo hosting
- [ ] Turn on GitHub Pages once: Settings → Pages → Source: **GitHub Actions** (then merge to `main`)

## Backend for usage data and trends (plan: docs/backend_plan.md)
- [ ] 🔏 Phase A, decide: privacy review; opt-in or opt-out; agency pick list and owner; retention; data and dashboard owners
- [ ] Phase B, ingest (MVP): Bicep (Static Web Apps, Functions, Azure SQL, Key Vault); `/api/events` and `/api/contact`; `scripts/gen_schema.py` allow-lists; telemetry block in the page (off unless `meta.telemetry_endpoint` is set); contract and privacy tests
- [ ] Phase C, report: suppressed reporting views; Power BI dataset with the 11 metrics; row-level security by agency; release markers
- [ ] Phase D, harden: WAF rate limits, alerts, Defender for SQL, retention jobs, load test, restore drill
- [ ] Phase E, launch: production deploy, custom domain, first monthly trend report
- [ ] Replace the free-text agency box with the approved pick list (needed before collecting data)

## Guardrail levels (from the 2026-12-04 audit, AUDIT.md §10)
- [ ] 🔏 Option 1 is live as an experiment (level shown under the sign). Still to decide with GTA; options 2 and 3 held for later. Decide how levels and signs relate: "Extra" is never shown and "Standard" appears on under 1% of routes, because stop / Check first signs replace the level. Options: show the level alongside the sign; don't count sign-raising factors towards posts; or lower the cut-offs

## From simulated user testing (docs/user_testing.md, 2026-12-04)
- [ ] 🔏 "What this means for you": 2–5 plain lines at the top of the results from triggered must / must-not lines and signs
- [ ] Procurement steps in the buyer's checklist when they answer "buying" (procurement officer currently gets an empty checklist)
- [ ] Order the checklist Must → Should → optional (May, labelled); show the personal-email exception as information
- [ ] Short PDF (1–2 pages) with the full rule list as an optional appendix
- [ ] Show the documents' timing words on steps; order steps by when they must happen
- [ ] Shareable link that reopens the same answers (in the address; nothing sent)
- [ ] 🔏 Agency mode ("answering for my agency or project") leading with agency duties
- [ ] Source links open at the cited page (#page=N); "report a problem" link once GTA names an owner
