# Simulated user testing: GTA AI Policy Check

**Date:** 2026-12-04 · **Method:** for each stakeholder, the scenario they would most likely bring, clicked through the current page (branch `claude/elegant-edison-hfwr2u`) in a browser, recording what the tool shows. The judgements are an expert walkthrough in each role, not research with real users; treat them as hypotheses to confirm with 5–8 real people per role.

## What each scenario produced

| Stakeholder and scenario | Signs | Guardrails | Rules that apply | Checklist steps | What applies lines | PDF size |
|---|---|---|---|---|---|---|
| **Agency CIO**: buying and building a public chatbot that uses resident data | Red stop ×2 (personal data; GenAI purchase) | Extra · 5 | 166 (28 must, 7 must not, 125 should) | 6, plus 7 for the agency | 221 | ~114,000 characters |
| **Sub-agency project manager**: piloting a staff chatbot with a vendor, unsure about data | Red stop (data, from Not sure) | Standard · 3 | 76 | 6, plus 4 | 123 | ~73,000 |
| **Case worker**: summarizing case notes in ChatGPT | Red stop ×2 (data; decisions about people) | Standard · 4 | 67 | 4, plus 3 | 114 | ~67,000 |
| **Communications officer**: AI images for a press release | None | Light · 2 | 63 | 3, plus 2 | 102 | ~59,000 |
| **Procurement officer**: RFP for a non-generative fraud-scoring system | Amber ×2 (GTA review; data authorization) | Standard · 3 | 90 (86 should) | **0**, plus 3 | 108 | ~54,000 |
| **HR manager**: AI to shortlist applicants | Red stop ×2 (data; decisions, "documents disagree") | Standard · 4 | 65 | 4, plus 3 | 109 | ~66,000 |
| **Developer**: Copilot for code | None | Baseline · 0 | 60 | 3, plus 2 | 102 | ~58,000 |

Every scenario took 3–6 questions, with no page errors.

## Findings by stakeholder

### 1. Agency CIO
*Wants: what my agency must do, what to approve or send to GTA, and evidence for leadership.*
- **Works:** the two red stops quote the exact SS-25-001 text and the GTA review form link; review mode shows who decides and where the documents disagree; the PDF is a citable record.
- **Missing:** the tool speaks to an individual employee. The CIO's own duties (pre-procurement review, incident reporting within 48 hours, the AI inventory) sit in a closed "For your agency" panel, after six steps written for staff.
- **Overload:** 166 rules and a PDF of about 60 pages. 125 are "should" items from the procurement guidelines; there is no prioritised summary.
- **Better:** an "answering for my agency or project" mode that leads with agency duties; a one-page executive summary; and, once built, the usage dashboard showing what staff ask about (see the backend plan).

### 2. Sub-agency project manager
*Wants: the order of approvals, who to contact, how long it takes, and something to hand to leadership.*
- **Works:** the "Not sure" answer is handled cautiously (red stop) and explains who to ask about data; the checklist can be ticked off; Start over and Download PDF are where they're needed.
- **Missing:** no sequence or timing. The checklist isn't in approval order, and timing the documents do give ("approved in advance", "prior to procurement", "within 48 hours") isn't shown on the steps. There's no way to share the result except a long PDF; a link that reopens the same answers would suit handoffs.
- **Better:** order the steps by when they must happen; show the documents' timing words on each step; a shareable link (answers kept in the address, so nothing is sent anywhere).

### 3. Procurement officer
*Wants: what to require of vendors, which reviews are needed before buying, and contract clauses.*
- **Works:** the amber Check first signs correctly flag GTA review before purchase (PS-23-001) and data authorization (SS-23-002 §6).
- **Broken:** the **checklist is empty**. Every procurement step is filed under "For your agency", although running the procurement is exactly this person's job.
- **Overload:** 86 "should" items from the procurement guidelines appear as one undifferentiated list, with no RFP-ready structure.
- **Better:** when someone says they are buying, put the procurement steps in their checklist; group procurement guidance by RFP stage (requirements, evaluation, contract terms), and offer it as a copyable checklist.

### 4. Frontline employee (case worker)
*Wants: a yes, no, or how, in one glance.*
- **Works:** the red stop is unmissable, quotes the rule ("PII … shall not be used as inputs to GenAI tools unless formally approved"), and appears before the details.
- **Missing:** a plain bottom line, such as "Don't paste case notes into a GenAI tool unless GTA has approved it. Ask your privacy officer first." The approval step admits the documents give no request process, which is honest, but it leaves the person stuck.
- **Better:** a two-to-three line "what this means for you" above everything, built only from the triggered must and must-not lines, with each line linking to its source.

### 5. Communications officer
*Wants: how to label AI images, and whether to cite AI.*
- **Works:** the labelling and citation rules are present and quoted.
- **Missing:** they're buried among 63 rules. The three that matter most for this task (label AI content, cite in an official document, disclose synthetic content in public contexts) aren't pulled forward.
- **Better:** the same "what this means for you" summary, from the rules this person's answers triggered.

### 6. HR manager
*Wants: can I use AI to shortlist, and what's off limits?*
- **Works:** honesty about the conflict: "May be prohibited … (the documents disagree)", showing both the prohibition and GS-25-001's "an HR department may consult with AI platforms".
- **Missing:** practical guidance through the conflict. The documents' own safe line is clear: AI may help, but "may not … scan and reject resumes automatically". Surfacing that sentence would answer the real question.
- **Better:** where documents disagree, show what both allow, as quotes; and log the conflict for GTA (already in `questions_for_gta.md`).

### 7. Developer
*Wants: confirmation that routine Copilot use is fine, and what to watch.*
- **Works:** Baseline guardrails, with no false alarm.
- **Overload:** still 60 rules and 102 lines for a low-risk use. The first two checklist steps, "Request Conditional Approval" (optional) and "Exception route for using a personal email address" (only relevant if they want a personal account), read as obligations.
- **Better:** order the checklist with Must first and label optional steps; show the personal-email exception as information, not a step.

### 8. Privacy officer and legal counsel
*Wants: exact text, citations, conflicts, currency.*
- **Works:** this is the tool's strongest audience. Every line has a verbatim quote checked against the PDF, with section, page, modal verb as written, effective date, and conflicts and open questions in review mode.
- **Missing:** source links open the PDF at page 1, not at the cited page; there is no way to report a suspected error in a quote or a mapping.
- **Better:** link to the cited page (`…/download#page=N` opens it in most browsers' PDF viewers); add a "Report a problem with this line" link to an owner GTA names.

### 9. GTA Office of AI (policy owner)
*Wants: trust in the content, and to know where staff struggle.*
- **Works:** the pipeline proves every quote and every answer path; `questions_for_gta.md` lists what needs their ruling; the content pipeline is documented.
- **Missing:** feedback and usage data (planned in `backend_plan.md`, not built); a simple way for policy staff to propose content edits without editing JSON.
- **Better:** the backend, phase A (decisions); a review queue for content changes.

### Everyone
- **The same three steps lead every checklist** (Conditional Approval, personal-email exception, compliant versions), whatever the scenario. They dilute the steps that matter.
- **The incident-reporting gap notice appears on every result.** It's true and useful once, but repetition trains people to ignore notices.
- **The PDF is complete but long** (30–60 pages). Most people need a short version, with the full one as an appendix.

## Recommendations, in priority order

| # | Change | Who it helps most | Size |
|---|---|---|---|
| 1 | **"What this means for you"**: 2–5 plain lines at the top of the results, taken from the triggered must and must-not lines and the signs, each linked to its quote | Case worker, comms, HR, developer | Medium |
| 2 | **Put procurement steps in the buyer's checklist**: when someone answers that they are buying, treat the procurement steps as theirs | Procurement officer, CIO, PM | Small |
| 3 | **Order and label the checklist**: Must first, then Should, then optional (May) steps marked "Optional"; show the personal-email exception as information | Everyone | Small |
| 4 | **Short PDF**: 1–2 pages (answers, signs, checklist, key musts), with the full rule list as an optional appendix | CIO, PM, procurement | Small–medium |
| 5 | **Timing on steps** where the documents state it ("in advance", "prior to procurement", "within 48 hours"), and steps in approval order | PM, CIO | Small |
| 6 | **Shareable link** that reopens the same answers (kept in the address; nothing sent) | PM → CIO handoffs | Small |
| 7 | **Agency mode** ("answering for my agency or project") that leads with agency duties | CIO | Medium |
| 8 | **Deep links to the cited page**, and a "report a problem" link once GTA names an owner | Legal, privacy, GTA | Small |
| 9 | **Usage dashboard** (backend plan, phase A onwards) | CIO, GTA | Large |

Items 1, 3 and 7 change what employees are told, so they need GTA's sign-off on wording. Items 2, 4, 5, 6 and 8 present the same verified content differently.
