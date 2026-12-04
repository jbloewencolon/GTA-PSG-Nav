# Simplifying the results page: three approaches

**Date:** 2026-12-04 · **Status:** Approach 3 chosen and built (2026-12-04), with Next steps as the default tab, a tool step linking to All rules, topic titles on bottom-line rows and the first GTA step open. Result: the checklist starts at 634 px on desktop (was 1,935) and 1,015 px on a phone (was 2,930); the main column has 272 words on load (was 605). The side panel was kept as it is.

## What changed, measured

The same answers (generative AI, writing for the public, official document, building, personal data: yes, decision: no) were run on three versions at 1280 px wide (and 390 px for phones).

| Version | Where the checklist starts | Words in the main column | Quotes on screen | Same PII rule shown |
|---|---|---|---|---|
| **A.** PR #2 (`0f88990`): everything open on one page | 959 px | 2,624 | 118 | — |
| **B.** Before user testing (`9d839e5`) | **984 px** (phone 1,398) | **330** | 10 | 4 times |
| **C.** Now (after Phases 1–3) | **1,935 px** (phone **2,930**) | 605 | 14 | **5 times** |

| Before user testing (B) | Now (C) |
|---|---|
| ![Results before user testing](images/results-review/before-user-testing.png) | ![Results now](images/results-review/now.png) |

**What pushed the checklist down (about 950 px):**

1. **"What this means for you"** (Phase 3) sits *above* the tabs: five full quotes, each with citation and link, plus a note. That is about 880 px on its own.
2. **The stop banner and the bottom line quote the same rule** back to back. The PII rule now appears five times: banner, bottom line, side-panel sign, side-panel factor and checklist step.
3. **The actions row grew** (Phase 2 and 3): Copy link, the "Include every rule" box and two lines of help text, about 60 px.
4. **Checklist stage headings and timing** (Phase 1) add a little height, but they are *inside* the checklist and help it read in order. They are not the problem.

**What worked before, worth keeping:** version B's top card was only the heading, the sign, one button and the tabs, so the checklist was on the first screen. The "one line, open for more" pattern you asked for in What applies (collapsed `details` lines) has tested well. Version A shows what happens when everything is open.

---

## Approach 1: Put it back where it was, and tuck the new parts away (small)

Go back to version B's layout. Keep the Phase 1–3 features, but move them out of the top card.

```
┌ What applies to this use ─────────────────────────┐
│ ⛔ Stop and check first                            │
│    GTA approval needed: personal or regulated data │
│    ▸ Read the wording                              │  ← quote collapsed
│ [Download PDF] [Share ▾]                           │  ← Copy link + "every rule" box inside
│ ▸ What this means for you (5)                      │  ← collapsed, one line
│ [ Next steps (9) ][ What applies ]                 │
└────────────────────────────────────────────────────┘
Your checklist …                                      ← back on the first screen
```

- Sign banner: keep the title. Put the quote behind "Read the wording".
- "What this means for you": one closed line with a count. Opened, it shows the quotes as now, minus any rule already shown in a sign.
- "Share ▾": a small menu holding Copy link and "Include every rule with exact wording". Help text goes inside it.
- **Result (estimate):** the checklist starts at about 850 px. Nothing is removed.
- **Effort:** small. Few test changes.
- **Downside:** "What this means for you" becomes easy to miss, which was the reason it was added.

## Approach 2: One line per item, open for detail (medium) — *recommended*

Use the What applies pattern everywhere: every item is one line, and a click opens the rest. Quotes are never shortened; they sit one click away.

```
┌ What applies to this use ─────────────────────────┐
│ ⛔ Stop and check first: GTA approval needed for   │
│    personal or regulated data            ▾ Why    │  ← one line; opens to the quote
│ What this means for you                            │
│  MUST NOT  Data privacy and confidentiality    ▾   │  ← topic title; opens to the exact quote
│  MUST NOT  Public-facing communications        ▾   │
│  MUST      Citing AI-generated content         ▾   │
│ [ Next steps (9) ][ What applies ]   PDF · Share   │  ← actions in one quiet row
└────────────────────────────────────────────────────┘
Your checklist                       0 of 4 done
BEFORE YOU CHOOSE OR START USING A TOOL
☐ 1 Consult GTA about compliant versions   SHOULD ▾  ← Where, timing and wording open on click
BEFORE YOU ENTER PERSONAL OR SENSITIVE INFORMATION
☐ 2 Approval route for PII, PHI …          MUST NOT ▾
```

- Bottom-line rows show the pill and the **topic title**, which is the tool's existing heading, not new policy wording. Opening a row shows the exact quote, citation and "Show in What applies". No rule is repeated from the sign.
- Checklist steps become one-line rows (tick box, number, title, pill). Opening one shows Where, the contact buttons, timing and exact wording.
- Side panel: the sign repeats only the title (it already does). The factor list folds into "Why this level ▸".
- **Result (estimate):** the checklist starts at about 650 px on desktop and about 1,000 px on a phone. The whole results page fits in about 1.5 screens with everything closed.
- **Effort:** medium. Changes `bottomView`, `simpleStep`, `signBanner` and the side panel. Updates test_report, test_personas, test_employee and test_steps.
- **Downside:** contacts and Where move one click down. If you want them visible, the first open step could start open.

## Approach 3: A Summary tab (medium–large)

Split the results into three tabs and keep the top card to a strip.

```
⛔ Stop and check first: GTA approval needed for personal data   [Why]
[ Summary ][ Next steps (9) ][ All rules (73) ]          PDF · Share
```

- **Summary:** the sign with its quote, "What this means for you" in full, the guardrail level and reasons, and the rule count by obligation (moved from the side panel).
- **Next steps:** the checklist exactly as now (still the default tab).
- **All rules:** today's What applies.
- The side panel shrinks to the guardrail dial and your answers.
- **Result (estimate):** the checklist starts at about 500 px. Each tab is short and has one job.
- **Effort:** medium–large. Changes the tab model, `goObl()` links and the PDF layout, and most results tests.
- **Downside:** the bottom line sits behind a tab, a third place to look. It also partly reverses your earlier choice to keep the rule count in the side panel.

---

## Comparison

| | 1. Tuck away | 2. One line each | 3. Summary tab |
|---|---|---|---|
| Checklist starts (desktop) | ~850 px | ~650 px | ~500 px |
| Bottom line visible without a click | No (count only) | **Yes** (titles) | No (separate tab) |
| Repeats of the same rule | 3 | **2** | 2 |
| Matches what users already know | Version B | What applies lines | New |
| Effort | Small | Medium | Medium–large |

**Recommendation: Approach 2.** It keeps the bottom line visible without the wall of quotes, it reuses the collapsed-line pattern you asked for and that already works in What applies, and it fixes the repetition. Parts of Approach 1, such as the Share menu, fit into it unchanged.

## Questions before building

1. Which approach?
2. Checklist steps: should the first step start open, so one contact is visible straight away?
3. For bottom-line rows, is the topic title acceptable as the one-line label (with the exact quote one click away)? Or should the row show the start of the quote?
