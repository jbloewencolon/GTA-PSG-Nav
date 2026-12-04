# Improvement plan: from simulated user testing

**Date:** 2026-12-04 · **Source:** [user_testing.md](user_testing.md) · **Status:** Phases 1–3 done (2026-12-04); Phase 4 (agency mode) is for later

## Decisions already made

| Topic | Decision |
|---|---|
| "What this means for you" | Exact quotes only: no new policy wording |
| Procurement steps for buyers | Move into the buyer's checklist, labelled "Usually your agency's step" |
| PDF | Short by default (1–2 pages); "Include every rule with exact wording" adds the full list |
| Page links | Keep GTA's official links; show "see page N" clearly beside each |
| Checklist order | By stage (when it happens), then Must → Should → Optional within each stage |
| Agency mode | Later phase |
| "Report a problem" | Not yet: wait until GTA names an owner |

## Review of the recommendations

What the code and data showed when each recommendation was checked:

| # | Recommendation | Verdict | Why |
|---|---|---|---|
| 1 | "What this means for you" | **Keep**, quotes only | The triggered Must / Must not lines and the sign provisions are already in the data; picking from them adds no new wording |
| 2 | Procurement steps in the buyer's checklist | **Keep** | Exactly three agency steps are about buying (SS-25-001-1.5-4, PS-23-001-POLICY-1, SS-23-002-3-1); the rule is clear-cut |
| 3 | Order and label the checklist | **Keep**, merged with 5 | Ordering by stage needs each step assigned to a stage; doing 3 and 5 together avoids reordering twice |
| 4 | Short PDF | **Keep** | The report builder already has every part; the short version is a subset |
| 5 | Timing on steps | **Keep, narrowed** | Only six steps have timing words in their text (verified word for word). Steps without timing show none; nothing is inferred |
| 6 | Shareable link | **Keep** | Answers can live in the page address (after `#`), which browsers never send to the server |
| 7 | Agency mode | **Later** (your choice) | Needs design and GTA wording; items 2 and 4 already help CIOs |
| 8 | Links to the cited page | **Changed** | Page links to GTA's site don't work reliably: three sources are web pages, and the 2025 links download the file. Show "see page N" instead |
| — | "Report a problem" | **Parked** (your choice) | Waits for an owner at GTA |
| 9 | Usage dashboard | **Separate track** | Already planned in [backend_plan.md](backend_plan.md); starts with its phase A decisions |

## Phase 1: a checklist that fits the person (items 2, 3, 5)

**Goal:** every person's checklist shows their real steps, in the order they happen, with the documents' own timing words.

**Stages** (assigned per step in `scripts/gen_site.py`; the timing words are copied from the step's provision and checked word for word by the build):

| Stage | Steps | Timing shown (verbatim) |
|---|---|---|
| Before you choose or start using a tool | Conditional Approval (*Optional*, May); Consult GTA about compliant versions (Should) | — |
| Before you buy | GTA approval before buying (Must); Consult the Office of AI before a contract (Must)†; Submit to GTA for review (Must)†; Business Solutions Review request (Must)† | "approved in advance"; "before entering into any contractual agreement"; "prior to procurement"; — |
| Before you enter personal or sensitive data | Approval route for PII, PHI or regulated data (Must not … "unless formally approved"); If you are unsure whether data may be entered (Should) | "unless formally approved" |
| While building or piloting | Report risks or ethical concerns (Must); sandbox steps for agencies | "Following successful sandbox evaluation" (sandbox step) |
| If something goes wrong | Incidents and misuse (agency steps, unchanged) | "within 48 hours" |

† Moved into the checklist when the answer to "buying or building" is *buying*, *both* or *Not sure*, labelled "Usually your agency's step". Otherwise they stay under "For your agency".

**Other changes:**
- The **personal-email exception** stops being a numbered step. It becomes a one-line note under "Before you choose…": "Use your state account; a personal email needs your agency's technology leadership to authorize it", with the quote.
- **May** steps get an "Optional" tag; the numbering follows the new order.
- The PDF's next-steps list uses the same order and stages.

**Changes:** `gen_site.py` (a `stage` and optional `timing` for each step, asserted against the provision text; procurement steps flagged `buyer`); `site/index.html` (`stepsView`, `simpleStep`, `buildReport`).

**Acceptance:**
- The procurement-officer scenario has its procurement steps in the checklist (today: 0). For a non-generative tool that is 2 steps (PS-23-001, SS-23-002); the third, consulting the Office of AI, applies only to GenAI (SS-25-001).
- The developer scenario's first step isn't optional.
- Every timing label is a verbatim substring of its provision (build assertion).

## Phase 2: share and cite (items 6, 8)

**Shareable link:**
- A "Copy link to these answers" button next to Download PDF. The address gets `#a=` with the answers (for example `#a=TYPE.generative~TASK.public_comms+legal~ROLE.build`) and the content version.
- Opening the link restores the answers and goes straight to the results. The agency and email are **never** in the link; the title screen still asks for the agency, pre-filled from this browser if saved.
- Works alongside `#review`. Unknown values are dropped, with a note: "This link was made with an older version; some answers were reset."
- Nothing is sent anywhere. `test_intro.py`'s off-site check still applies.

**Page text:** the source chip becomes "Open the GTA source · see page N" (web-page sources say "see section …"), on screen and in the PDF.

**Acceptance:** a link made on one route, opened in a fresh browser, reproduces the same rule count, signs and checklist. The link contains no agency or email.

## Phase 3: the bottom line and the short PDF (items 1, 4)

**"What this means for you"** (top of the results, both tabs):
- Up to five **exact quotes**, chosen in this order: the provisions behind any red or amber sign; then *Must not* lines from topics your answers triggered; then *Must* lines from those topics. One per topic, no duplicates.
- Each shows its pill, the quote and its citation, and links to that line in What applies (opened and highlighted).
- If nothing is triggered: "Your answers don't add rules beyond the everyday ones; see What applies for those."
- **Caveat:** choosing *which* quotes lead is the tool's judgement. The rule is recorded in `questions_for_gta.md` for GTA to confirm.

**Short PDF by default:**
- Contents: header, answers, summary, the "What this means for you" quotes, and the checklist by stage, in about 1–2 pages.
- A checkbox beside the button, "Include every rule with exact wording", adds the current full report as an appendix.

**Acceptance:**
- Each scenario's short report is under about 8,000 characters (today 54,000–114,000).
- Every bottom-line quote matches its provision text exactly (test against `data.json`).
- The full option still contains all exact wording.

## Phase 4: agency mode (item 7), later

- **Design first:** a choice on the title screen or results, "I'm answering for myself / for my agency or project".
- **For agency or project:** the checklist leads with agency duties (procurement reviews, sandbox, incident reporting, inventories), shows "who decides" without review mode, and adds a one-page executive summary to the PDF.
- **Needs** GTA wording sign-off and a short test with 2–3 CIOs or project leads.

## Parked

- **"Report a problem with this line":** waits for GTA to name an owner. Ready to add as a link once there is one.
- **Usage dashboard:** [backend_plan.md](backend_plan.md), starting with its phase A decisions.

## How each phase is verified

- **New `tests/test_personas.py`** runs the seven user-testing scenarios with acceptance checks: procurement checklist not empty, short PDF size, bottom-line quotes verbatim, share-link round trip. It joins CI.
- The existing 10 suites, the quote check against the PDFs, and the accessibility audit must still pass. Screenshots, README and `docs/user_testing.md` are refreshed at the end of each phase.

## Order and size

| Phase | Items | Size | Needs GTA sign-off? |
|---|---|---|---|
| 1 | Checklist by stage, buyer steps, timing, Optional tags | Small–medium | Confirm stage assignment (tool's judgement; recorded) |
| 2 | Shareable link, "see page N" | Small | No |
| 3 | Bottom line (quotes), short PDF | Medium | Confirm the quote-selection rule (recorded) |
| 4 | Agency mode | Medium–large | Yes |

Phases 1–3 don't depend on one another, but doing them in order keeps the PDF consistent (Phase 3's short PDF uses Phase 1's stages).
