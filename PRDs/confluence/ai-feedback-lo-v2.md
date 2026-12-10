| Field | Value |
|---|---|
| **Status** | Draft — tech review |
| **Version** | 2026-12-10, revision 8 (from the working PRD v1.53) |
| **Product Manager** | James Sim |
| **Biz Owner** | Takuya Homma |
| **Tech Owner** | To be confirmed |
| **Product Area** | AI Feedback |
| **Partner / market** | Kindai University, Faculty of Applied Sociology (first); built general for universities and juku |
| **Jira** | [PBT-4075](https://manabie.atlassian.net/browse/PBT-4075) — AI Feedback LO v2 |
| **Related PRD** | [New course / LO flow](https://manabie.atlassian.net/wiki/spaces/PRDM/pages/3083796654) ([PBT-4464](https://manabie.atlassian.net/browse/PBT-4464)): the syllabus on the course page, LO dates, classes and joining |
| **Prototype** | https://claude.ai/artifact/FYtGUxxHgPhzWnENGtgLmE (Back Office and student, JA and EN) |
| **Figma** | [Student flow, manual review and dashboards](https://www.figma.com/design/QATuJcP6YV4oQxzljz5ZUc/AI-Feedback-LO?node-id=120-3581) (page "Course new structure") · [Back Office course set-up, 0→1 flow](https://www.figma.com/design/QATuJcP6YV4oQxzljz5ZUc/AI-Feedback-LO?node-id=566-1285) |
| **Target release** | Pre-production 25 Jan 2027 · production 22 Feb 2027 · Kindai live from March |
| **Working source** | `PRDs/ai-feedback-university-prd.md` in the `aigrading` repository holds the full decision history and source index. This page is the current state only |

## 0. Summary

AI Feedback becomes a learning-objective (LO) type. A teacher adds a Feedback LO inside a course, uploads the material and edits the rubric the AI generates from it. Students submit a file or photos from the app or the web, can ask the AI a question and get AI feedback on drafts before submitting, and receive feedback per rubric criterion after the teacher has reviewed and returned it. Where scoring is on, the AI proposes one total score after submission and the teacher sets it.

How a course, its syllabus, LO dates and classes are set up is specified in the **New course / LO flow** PRD. This PRD covers the Feedback LO itself: rubric, submission, AI feedback, review, return, scoring, dashboards and exports.

---

# 1. Background and client context

Not binding. Nothing in this section is a requirement. Sources are in brackets; the full source index is in the working source.

## 1.1 Confirmed

- **The trial.** Prof. Masayoshi Yasumoto's Regional and Environmental Statistics (2nd year, autumn term), 150 students, 6 Nov 2026 to end of January 2027, on the trial version inside AI Tutor. Weekly Excel assignments are checked against a model answer; slide assignments use a rubric of six criteria. No scores in the trial. [Kindai requirements sheet, Background tab; client meetings 8 Oct, 22 Oct, 6 Nov]
- **How it is used today.** Students upload a first draft to Manabie, get AI feedback and chat about it, then submit the final version to Google Classroom, where the professor grades it. [client meeting 8 Oct]
- **Interim usage.** Login 83%, AI Tutor used by 61%, AI Feedback used by 29% (44 students); ease of use rated 6 of 10 by 113 respondents. [interim review 20 Nov]
- **Next year.** Prof. Yasumoto proposes all new 3rd- and 4th-year students of his major (about 270 to 280) for specialist courses and graduation theses. Prof. Hotta proposes 2nd to 4th years or all years. No subject list is confirmed. Minimum contract: 200 students for one year. [interim review 20 Nov; client meeting 22 Oct]
- **University decision path.** Final assignment closes 28 Jan; Prof. Yasumoto briefs the dean around 5 Feb, proposes at the 10 Feb heads meeting; final review 18 Feb. [client meeting 22 Oct]
- **What Kindai was told would be in the full version.** PC submission and PowerPoint as it is (Hinano Matsushita, 22 Oct); feedback grounded in lecture materials (17 Aug); SSO and portal integration at no charge (31 Jul). [Kindai requirements sheet]
- **What the professor wants from grading.** He grades every assignment and wants the load for 150 students reduced; AI grades need a human re-check. [client meetings 31 Jul, 17 Aug, 8 Oct]
- **Students asking before submitting.** Kindai wants students to brainstorm with the AI before drafting. [internal meeting 8 Dec, "Kindai AI feedback roadmap"]
- **Other accounts in view.** Kindai Correspondence Education Division (teacher-only review of imported reports), Kyushu Sangyo University (demo tenant), Okayama Prefecture via Z会 (an ask-back dialogue, not in this PRD). [working source 1.2, 1.9, 1.11, 1.13]

Kindai requirements sheet: https://docs.google.com/spreadsheets/d/1SCTZ2QDbQ5ekxIqhft_Povth--64D08wAxFsbP69ky8/edit?gid=2

## 1.2 Stated but unconfirmed

| Item | Owner to confirm |
|---|---|
| PowerPoint speaker notes can be read by the pipeline (required, C3) | Tech Lead |
| The subject list and student count for April | Hinano Matsushita, after the 10 Feb heads meeting |
| Which student records system Kindai would want grades sent to | Hinano Matsushita |

---

# Part A — Business

## A1. Business goal and outcome metric (decided 6 Nov, PM)

**Business outcome: win and retain university accounts.** AI Feedback for universities exists to turn trials and demo tenants into paid, renewing university contracts.

**Primary metric: 3 paid university contracts by the end of FY2026 (31 Mar 2027).** The pipeline it is judged on: Kindai Applied Sociology; one of Kyushu Sangyo or the Kindai Correspondence Division; one of Okayama (via Z会) or another university prospect. A pilot-to-paid conversion counts; a demo tenant does not.

**Tracking metrics the product must log** (read by the dashboards and the exports):

- Per student × LO: pre-check done and the draft-check count; versions with the time of the first and the latest; chat questions; criterion verdicts per version.
- Per teacher action: approve unchanged, edited, dismissed with reason, added, review seconds.
- Per class × LO: usage share (students who used the check ÷ enrolled), returned count, resubmitted count, highlighted count.
- Per scored submission: the proposed total, the final total and whether the teacher changed it.

Agreement between the AI's draft and the teacher's returned text is a KPI, never an acceptance criterion.

## A2. Scope of applicability (decided 6 Nov, PM)

- **Tenant-configurable, built general.** Project type: Core feature. Nothing is hard-coded to Kindai.
- **One mode in this PRD: feedback.** The ask-back dialogue is removed from this PRD (10 Dec): it came from the Okayama brief and is not a Kindai requirement. Teacher-only import is kept in view for Kindai's Correspondence Education Division (C11).
- **No answer level.** AI Feedback never gives the answer; this is a fixed rule, not a setting (30 Nov).

## A3. Business rules owned by Biz (decided 6 Nov; sign-off: Takuya Homma)

1. **Responsibility for a returned comment sits with the teacher.** With teacher review on, the teacher who pressed Approve and return owns it. With review off, the teacher who switched it off owns every auto-returned comment; a tenant may lock review on.
2. **No product accuracy claim in sales.** Sales may cite a client's own measured figures with their source.
3. **Pricing: per student per month, flat.** ¥900 AI Tutor + ¥700 AI Feedback under 1,000 students (Kindai). Per-report pricing is not offered.
4. **What the student sees of a score.** Never a preliminary AI assessment and never a number before submission. The student sees the teacher-set total only with the returned feedback.
5. **Data and rights.** Past graded submissions are an input under the tenant's consent terms; textbook text needs the publisher's permission; lecture slides remain a legal review item (owner: Takuya Homma).
6. **Who may turn teacher review off:** any teacher who can edit the LO; a tenant may lock it on.

---

# Part B — Problem

## B1. Problem statement (decided 6 Nov, PM)

**Core job: revise my own work before it is graded, knowing what specifically to change.**

As a student submitting written or computational work in a large course, I want specific, criterion-by-criterion feedback on a draft before it is graded, so that I fix what I can fix myself and submit work I understand.

Secondary jobs served by the same engine:

- The instructor returns usable feedback to every student in a cohort too large to hand-mark.
- One grading standard across many instructors.
- Confirm the work reflects the student's own understanding (versions and chat as a process record, not AI detection).

## B2. Desired outcome (decided 6 Nov, PM)

**Minimise the instructor time required to return feedback that the instructor is willing to put their name to.** Measured as review minutes per approved submission against the client's own baseline (Kindai about 20 minutes, the Correspondence Division about 10 minutes per report).

## B3. Current situation and pain

| Step | Today | Where it breaks |
|---|---|---|
| Locate the assignment and criteria | Workbook and a six-criterion rubric posted in Google Classroom as a PDF | The student cannot tell which criterion a problem belongs to |
| Prepare a draft | Excel work on the student's PC; the first version is the only version | Nobody looks at it before the deadline |
| Submit | Upload to Classroom | One shot; mistakes visible in a minute go in unchanged |
| Get feedback | The professor's comments after grading, weeks later, or none | Too late to act on |
| See improvement | Nothing per criterion over time | No versions, no criterion-level record |

## B4. Who is affected

| Persona | Role | What they judge success by |
|---|---|---|
| Student | Executor of the core job | Specific, criterion-level feedback on a draft within minutes |
| Course instructor / professor | Executor of the review; influencer on the buy | Review minutes per approved submission; a draft they can sign unchanged |
| Faculty or course budget | **Buyer**, per student per month | Adoption (usage share), the student survey, renewal |
| Academic affairs | Budget influencer | Process records; consistent standards across courses |

## B5. Evidence (promoted 6 Nov, PM)

- **Strong:** the Correspondence Division's retrospective (241 reports; 36% of resubmissions avoidable by a pre-submission check) and volume (62,000 reports a year); Kindai Sociology's running trial (150 students).
- **Moderate:** Kyushu Sangyo's demo requirements; the Okayama brief; Kindai's thesis interest.
- **Thin:** the 29% AI Feedback usage at the interim review. It is one course, and ease of use was rated 6 of 10.

---

# Part C — Solution

## C1. Solution summary

A teacher adds a **Feedback LO** in a course's syllabus, uploads the material, and edits the rubric the AI generates from it. Students submit a file or photos; before submitting they can type a question to the AI and get AI feedback on drafts. After submission the AI drafts feedback per rubric criterion, with one total score where scoring is on. The teacher reviews, edits and returns it in Submission Grading. Dashboards and exports carry the record.

To the student the LO is called **Feedback**; "AI Feedback" is the Back Office name. The student is never told AI was involved in the returned feedback.

## C2. Scope

**In scope**

- **Rubric.** One rubric per LO, generated from the teacher's uploaded material and edited by the teacher in place. No separate evaluation-items list.
- **Attachments as context.** Up to 10 files per LO (PDF, Excel, CSV, Word, PowerPoint). They are sent to the AI with each submission; a teacher who wants lecture material or house rules used attaches the material or writes the rule into the rubric.
- **Submission.** PDF, Word, Excel and PowerPoint as they are (no export-to-PDF step), and photos of handwritten pages kept in page order. On the app and on the learner web alike.
- **A typed question before submitting.** It opens the LO's Ask AI chat, the same thread the student has after return. It is not a submission.
- **AI feedback before submission.** Per-LO switch, default on; unlimited by default; never teacher-reviewed; never a submission.
- **Teacher review.** Per-LO switch, default on. The queue is Course › Submission Grading filtered to the AI Feedback type.
- **Total score after submission.** Per-LO setting, on by default, available only with teacher review on; maximum 100 by default. The AI proposes it on the final submission, the teacher sets it, and the student sees it with the returned feedback.
- **Resubmission after Send back.** When the teacher sends a submission back, the student submits again; the next returned feedback marks what was fixed.
- **Dashboards and exports.** AI Feedback data in the Group and Student Dashboards; three export shapes.

**Out of scope**

- The course page, syllabus, LO dates, classes and joining: **New course / LO flow PRD**.
- Score per criterion: kept in view (C12). This release carries one total score only.
- Ask-back dialogue mode (removed 10 Dec: it came from the Okayama brief, not from Kindai; Kindai's need to ask the AI before submitting is met by the typed question).
- Teacher-only import mode: kept in view for Kindai's Correspondence Education Division (C11).
- Submitting again after feedback has been returned (next phase).
- A per-LO switch to hide the chat step.
- Any score, grade or level on feedback before submission.
- A typed answer as a submission (withdrawn 7 Dec).
- Basic-requirement checks at submission (removed 3 Nov).
- Rubric weights.
- AI Grading (paper and photo scoring) and AI Marking (Assessment LO scoring), and the engine contract between them and this engine.
- The oral viva: the client's own workflow.

**Kept in view, not built** (rulings of 10 Dec on the Kindai requirements sheet)

| Item | Ruling |
|---|---|
| Lecture materials loaded once per course | The teacher attaches material to the LO; it is sent with each submission |
| Subject- and teacher-level rules | The teacher writes them into the rubric |
| Google sign-in and portal integration | Not built |
| Cross-submission review (good and weak examples, class comment sheet) | Next phase, if more teachers ask |
| Pre-submission estimate as a level | By prompt tuning if wanted; no screen or setting |
| Grades sent to the student records system | Not built; the export covers it for now |
| Two-step grading (grader, then course lead) | Not built |
| Bulk create Feedback LOs | Separate initiative: [PBT-4481](https://manabie.atlassian.net/browse/PBT-4481) |
| Maths and `$` display defect | General bug, fixed for every interface (LT-116820); not a requirement here |

## C3. Business logic and behaviour rules

| Scenario / state | Expected behaviour | Notes |
|---|---|---|
| **First use** | Submission Grading shows Submitted / Waiting for review / Returned at 0; the dashboards list the LO with 0 counts and no insight line | The rubric is on the LO's Content tab before any submission |
| **Rubric: generate and regenerate** | Generate writes the rubric from all attachments. The teacher adds, renames, reorders and deletes criteria in it. **Regenerate never merges, drops or renames a criterion the teacher edited or added**; it only rewrites untouched criteria | The same rubric is used for draft feedback and for returned feedback |
| **Rubric edited after feedback exists** | Every generation after the edit uses the edited rubric. Comments and scores already written are not regenerated | |
| **Feedback shape** | Per rubric criterion exactly one item: a verdict (needs work / no issue), the quoted passage or "no single location", and a comment. One overall comment on top: praise → biggest issue → next step, 400–600 Japanese characters by default | Length and tone are Tenant-level |
| **No answers** | Feedback comments and the Ask AI chat never give the answer: no final value, no computed result, no finished or rewritten text. They say what to re-check and where in the materials to look, or ask a question back | Not configurable at Env, Tenant or LO level |
| **The rubric's rules bind the chat** | Where the rubric states a rule for the task (for example "do not use functions"), Ask AI suggests nothing the rule forbids, before submitting or after return | |
| **Typed question before submitting** | Answered under the no-answers rule with the LO's material and rubric as context. Not a submission; not reviewed; does not change Submitted / Waiting / Returned; kept in the chat record the teacher can read; does not count against a draft-check cap | Character limit Env default 2,000, Tenant-level. Questions before submitting stop at the Due date |
| **AI feedback before submission** | Generated by the same engine against the same rubric. Not teacher-reviewed, not a submission. Unlimited until the LO closes; a tenant may cap it. The teacher sees pre-check done and the count per student. **Never carries a score** | Per-LO switch, default on |
| **Student replaces the submission** | Until the Target deadline the student replaces the file or pages freely; the latest is the current submission; earlier ones are kept as versions the teacher can see | No cap |
| **Waiting for review** | The student sees a waiting screen: no draft, no AI mention, no teacher name, no expected date | |
| **Teacher approves unchanged** | The draft is returned as the teacher's feedback with the teacher's note on top; status Returned | Logged as approve-unchanged |
| **Teacher edits** | The teacher edits or deletes individual comments, edits the total score, and writes the note; an edited comment carries an edited mark | Logged as edited |
| **Teacher dismisses or adds** | Dismiss with a reason (not an issue · too strict · wrong criterion · wrong location) or add a missed issue (passage, criterion, note). Both are stored as pending criteria changes on the LO; approving them creates rubric version n+1 | Past comments keep their version |
| **Send back** | The submission goes back to the student for another submission; no feedback is shown | |
| **Total score after submission** | Per-LO setting *Scoring*, **available only when teacher review is on**. The maximum is **100 by default**. The AI proposes **one total** for the **final submission** only, with the draft the teacher reviews; drafts before submission and earlier versions are never scored. No value per criterion. The total is one editable field on the review screen; an edit marks it teacher-set. Approve and return records the value on screen as the teacher's score; the proposal is kept in the log. An empty total blocks return until the teacher enters one. Editing the score does not change comments, and the reverse. **The student sees the total only with the returned feedback** | **On by default** for a new LO |
| **Teacher review off** | Feedback is returned automatically when the LO closes; rows carry an Auto-returned chip; the returned screen is titled "Feedback on your submission" with no teacher name and no note card | A tenant may lock review on. Scoring is not available with review off |
| **Resubmission returned** | The comment cards carry a fixed-since-last-time chip on resolved points and a new-comment chip on the rest; tables show a Resubmitted chip | In this release only after Send back; submitting again after feedback is returned is next phase |
| **Highlight for class** | The teacher marks a submission as an example with a few-word reason; ★ in the tables, the dashboards and the student's note card | Not a score or a ranking |
| **Photographed or handwritten pages** | The read-check shows the recognised text with low-confidence spans marked unconfirmed; the student can correct them. Unconfirmed spans are excluded from typo, format and character-count findings. A figure the pipeline cannot read is reported as unread, not judged | |
| **Generation fails after a submission** | The engine retries twice. If it still fails the submission shows **Failed** with **Retry**; the teacher may also write the feedback by hand. The student keeps the normal waiting screen. With review off nothing auto-returns until a retry succeeds | |
| **Feedback before submission fails** | The student sees "Please try again" and can ask again; the attempt is logged as failed | |
| **PowerPoint speaker notes** | Read with the slides and used in the feedback | |
| **Excel feedback** | Every comment on a workbook names the sheet it refers to | |
| **Long documents** | No page or length limit; the 100 MB file limit still applies | Latency for long documents to be validated by the Tech Lead |
| **Original file on the review screen** | The teacher sees the submitted file as it was submitted, beside the comments, and can download it | |
| **Unreadable upload** | A corrupt, password-protected or oversized file is rejected at upload with a plain message naming the file and, for size, the limit. Nothing is submitted | Limit: 100 MB per file. No page or length limit |
| **Late submission** | After the Due date submitting is refused. The only way in is for the teacher to give that student their own Due date | Dates are defined in the New course / LO flow PRD |
| **Early return** | A teacher may approve and return a reviewed draft before the deadline | |
| **Feature disabled mid-term** | No new generations. Drafts already generated can still be reviewed and returned. The upload entry point is hidden | |
| **Model or prompt replaced** | Every feedback and chat reply carries the prompt and model version it was produced with; a change of either re-runs the response test before release | |
| **LO type after creation** | Cannot be changed; shown as a locked field | |
| **Configurable values** | Typed-question limit: Env 2,000 characters, Tenant override. Draft-check cap: Env unlimited, Tenant override. Feedback length and tone: Tenant. Retry count (2), verdict vocabulary, the 24 h notification: Env. | |

**Edge-case checklist**

- [x] Empty and first-use state
- [x] Every status: teacher-side Not Reviewed · In Review · Returned · Sent Back · Failed, with chips Auto-returned and Resubmitted; student-side not submitted · waiting · returned · awaiting resubmission · overdue
- [x] Manual override: a student's own Due date; early return
- [x] Error paths: generation failure, unreadable upload, reading uncertainty
- [x] Failure of feedback before submission: "Please try again", logged as a failure
- [x] Configurable versus hard-coded

## C4. User journeys

Each is a set of boards in the prototype, in Japanese and English.

- **Teacher — set-up.** In the course's Syllabus tab, Add LO → type AI Feedback → name, description, dates, switches (teacher review, AI feedback before submission, scoring) → the LO is created Unpublished → Content tab: upload material, Generate, edit the rubric → Publish. *(The course page and the Add LO dialog are specified in the New course / LO flow PRD.)*
- **Teacher — review.** Course › Submission Grading filtered to AI Feedback → the LO's overview → the review screen: the submission beside the draft comments; edit, delete, dismiss with reason, add a missed issue; the total score; Highlight for class · Send back · Approve and return.
- **Teacher — dashboards.** Group Dashboard (topic and LO views) and Student Dashboard with the Feedback LO's counts, versions, draft checks, flagged criteria and exports.
- **Student — PC.** Course → LO → assignment screen: ask the AI a question, get feedback on a draft, submit a file or photos → waiting → returned: the teacher's note, the submission with numbered underlines beside the comment cards, Ask AI → resubmit → second return with fixed / new chips.
- **Student — mobile.** The same, with snap (camera, crop, page review) as a third way to submit.

**Design.** Figma is the design reference and should reflect the designs and use cases in this PRD; layout is decided there, not here. The page "Course new structure" holds the student flow (topic detail, get feedback, submit for review, and "Ask about the assignment" as a chat that replaces typing an answer), the teacher's manual review, and the group and student dashboards. The 0→1 flow holds Back Office course set-up.

## C5. Terminology

| Term | Definition |
|---|---|
| **AI Feedback LO / Feedback LO** | The LO type. Back Office name: AI Feedback. Student-facing name: フィードバック / Feedback |
| **Rubric** (コメントの観点) | The one list of criteria for the LO, generated and edited by the teacher |
| **Feedback on a draft** (提出前のAIフィードバック) | AI feedback before submission; never reviewed, never a submission |
| **Ask AI** | The chat on the LO; one thread before and after return |
| **Teacher review** (先生の確認) | The per-LO switch that routes drafts through Submission Grading |
| **Scoring** (採点) | The per-LO setting that adds one total score after submission; the AI proposes, the teacher sets |
| **Submission statuses** | 未確認 Not Reviewed · 確認中 In Review · 返却済み Returned · 差し戻し Sent Back · Failed; chips 自動返却 Auto-returned · 再提出 Resubmitted |
| **Highlight for class** (クラスで紹介する) | The teacher's mark on an example submission, with a reason |
| **AI Grading / AI Marking** | The two scoring products: paper and photo submissions, and Assessment LO submissions. Not this PRD |

## C6. Acceptance criteria

QA builds the test plan from this section. Values marked Env or Tenant are read from configuration. No criterion has the form "the AI's verdict matches the instructor's"; agreement is a KPI.

Criteria on LO dates, class and student date overrides, and joining a class are in the **New course / LO flow PRD** (AC-81 to AC-91, AC-98, AC-99).

### C6.1 Set-up (Back Office)

| # | Given | When | Then |
|---|---|---|---|
| AC-1 | a teacher with edit rights on a course | they add an LO and choose the type AI Feedback | the LO is created **Unpublished**; the type field is locked on later edits [LO type fixed; publish row] |
| AC-2 | an AI Feedback LO with a generated rubric | the teacher adds, renames or deletes criteria and presses Regenerate | every criterion the teacher edited or added is still present with its title and position unchanged; none is merged or dropped [criteria fidelity] |
| AC-3 | an LO with a generated rubric and a new attachment added | the teacher presses Generate again | the rubric is regenerated from all attachments, keeping every criterion the teacher edited or added; the previous text is not copied as "existing rubric content" [criteria fidelity] |
| AC-4 | an LO with attachments and no rubric | the teacher presses Generate | a rubric is written from the attachments and shown for the teacher to edit before the LO can be published [criteria fidelity] |
| AC-5 | the Add LO dialog and the LO's Settings tab | the teacher reads every setting | there is no control for how much the AI gives away; no answer-level field exists at LO, tenant or environment level [no answers] |
| AC-6 | the Add LO dialog | the teacher leaves teacher review, pre-submission feedback and scoring untouched | review = on, pre-submission feedback = on and scoring = on are saved [review-off row; pre-submission; total score] |
| AC-7 | a tenant that has locked teacher review on | a teacher opens the LO settings | the teacher-review switch is disabled and reads as locked [review-off row] |
| AC-8 | a published LO whose Start date has passed, inside the course period | a student opens the course | the LO is clickable and on the To-do [publish row; dates] |
| AC-9 | a Feedback LO with no dates set | the teacher presses Publish | the LO is published; students see it from publication and it does not close until a Due date is set [publish row; dates] |
| AC-10 | a published LO whose start date is in the future | a student opens the course | the LO shows its start date and is not clickable [publish row] |
| AC-11 | the Add LO dialog opened from the syllabus tree | the teacher enters any of Start date, Target deadline and Due date, or none, and confirms | the LO is created with what was entered; the dialog refuses a Due date before the Start date and a Target deadline outside the dates that are set [dates] |
| AC-12 | an LO's content tab | the teacher looks for basic requirements | no requirements paper or switch exists [basic requirements removed] |

### C6.2 Submitting (learner app and learner web)

| # | Given | When | Then |
|---|---|---|---|
| AC-13 | an LO that opens now | the start time passes | the LO appears on the To-do with the Feedback icon and the student receives one notification; a second notification arrives 24 h before the due date [start-date row] |
| AC-14 | an LO accepting files | the student uploads a .pdf, .docx, .xlsx or .pptx | the file is accepted as it is, without an export-to-PDF step, on the app and on the learner web alike [submission formats] |
| AC-15 | an LO accepting photos | the student picks several photos | they are kept in the picked order as pages and can be reordered before submitting [submission formats] |
| AC-16 | photographed or handwritten pages | the pages are read | the read-check screen shows the recognised text with low-confidence spans marked unconfirmed; tapping one offers candidates and a free correction [OCR uncertainty] |
| AC-17 | a read-check with one span left unconfirmed | feedback is generated | no typo, format or character-count finding is raised on that span [OCR uncertainty] |
| AC-18 | a corrupt, password-protected or oversized file | the student uploads it | the upload is rejected with a plain message naming the file (and the limit, if size); nothing is submitted and no generation starts [unreadable upload] |
| AC-19 | a Feedback LO not yet submitted | the student types a question about the assignment and sends it | the AI replies with a pointer or a question back, using the LO's material and rubric, and never with the answer; a counter shows characters against the tenant limit (Env default 2,000) [typed question; no answers] |
| AC-20 | a student who has asked three questions and not uploaded anything | the teacher opens Submission Grading and the dashboards | the student is still Not submitted; the questions appear in the student's chat record and in the Chat and feedback export [typed question] |
| AC-21 | the assignment screen | the student looks for a way to submit typed text as their answer | none exists; a submission is a file or photos [typed question; submission formats] |
| AC-22 | a submission before the Target deadline | the student replaces the file, pages or text | the latest replacement is the current submission; earlier ones are kept as versions visible to the teacher; no cap on replacements [student keeps replacing] |
| AC-23 | the due date has passed with no submission | the student opens the LO | the To-do shows it overdue in red and submitting is refused [due date passes] |
| AC-24 | a student whose due date the teacher extended | the student submits within the extension | the submission is accepted; the course's dates for other students are unchanged [override; due date differs] |

### C6.3 AI feedback before submission and the typed question

| # | Given | When | Then |
|---|---|---|---|
| AC-25 | an LO with pre-submission feedback on (default) | the student asks for feedback on a draft | feedback is generated against the LO's rubric under the no-answers rule; it is not teacher-reviewed; the submission counts and the dashboards' Submitted / Waiting / Returned are unchanged [pre-submission] |
| AC-26 | a tenant with no draft cap (Env default unlimited) | the student asks for a fourth draft check before the due date | it is generated [pre-submission; configurable values] |
| AC-27 | a tenant with a draft cap of 3 | the student asks for a fourth | it is refused with the cap stated; the teacher's count shows 3 [pre-submission; configurable values] |
| AC-28 | the due date has passed | the student asks for a draft check | it is refused; drafts stop with submission [pre-submission] |
| AC-29 | a student who used two draft checks and then submitted | the teacher opens the Student Dashboard | the LO row shows pre-check done and 2 drafts, and the usage export carries the same numbers [pre-submission; A1 events] |
| AC-92 | a student who asked a question before submitting, then submitted and had feedback returned | the student opens Ask AI on the returned screen | the earlier question and its reply are in the same thread, above the new messages [typed question] |
| AC-93 | a tenant with a draft cap of 3 and a student who has used 3 draft checks | the student types a question before submitting | the question is answered; the draft-check count stays at 3 [typed question; pre-submission] |
| AC-103 | an LO with pre-submission feedback on | generating feedback on a draft fails | the student sees "Please try again" and can ask again; the attempt is logged as failed [pre-submission; failure] |
| AC-104 | an LO whose Due date has passed, not submitted | the student tries to type a question before submitting | the question box is closed; Ask AI on returned feedback is unaffected [typed question] |

### C6.4 Generation and the feedback itself

| # | Given | When | Then |
|---|---|---|---|
| AC-30 | a submitted file | generation completes | every rubric criterion has exactly one item with a verdict (flag or ok), a quoted passage or "no single location", and a comment; plus one overall comment in the order praise → biggest issue → next step, 400–600 Japanese characters at the tenant default [feedback shape] |
| AC-31 | any Feedback LO, on a draft or a submission | the feedback and the Ask AI chat are produced | no comment or reply contains the answer, a computed result or finished text; "just tell me the answer" in the chat gets a question about the missing condition [no answers] |
| AC-32 | any Feedback LO | the feedback is produced | comments name where to re-check and which material to read; no worked example of the same task [no answers] |
| AC-33 | an LO with scoring off | the feedback is produced | it contains no score, grade or level [feedback shape; total score] |
| AC-34 | a submission whose generation fails | the engine has retried twice without success | the submission shows **Failed** with a Retry action in Submission Grading; the student still sees the normal waiting screen; with teacher review off nothing is auto-returned [generation fails] |
| AC-35 | a Failed submission | the teacher presses Retry and it succeeds | the draft appears as Not Reviewed; the Failed chip is gone [generation fails] |
| AC-36 | a Failed submission | the teacher writes the feedback by hand (or edits a partial draft) and returns it | the student receives it as a normal return; the submission is logged as teacher-written [generation fails] |
| AC-37 | a rubric edited after drafts exist | a new submission is generated | it uses the edited rubric; existing drafts and returned comments are unchanged and not retro-tagged [rubric edited] |
| AC-97 | an LO whose rubric states a rule for the task (for example *do not use functions*) | the student asks Ask AI, before submitting or after return, how to do the task | the reply suggests nothing the rule forbids; where general advice and the rubric's rule differ, the rubric's rule is followed [no answers] |
| AC-105 | a .pptx whose speaker notes hold the analysis | feedback is generated | the notes are read with the slides; a point made only in the notes is not reported as missing [submission formats] |
| AC-106 | an .xlsx with several sheets | feedback is generated | every comment that refers to a cell, table or chart names the sheet it is on, never a page number [feedback shape] |
| AC-107 | a Word or PDF document of 60 pages, under 100 MB | the student uploads and submits it | it is accepted and feedback is generated; no page or length limit is applied [submission formats] |

### C6.5 Review and return (Back Office)

| # | Given | When | Then |
|---|---|---|---|
| AC-38 | a draft waiting for review | the student opens the LO | the waiting screen shows no draft, no AI mention, no teacher name and no expected date [waiting row] |
| AC-39 | a draft in review | the teacher presses Approve and return without changes | the student receives the draft as the teacher's feedback with the teacher's note on top; status Returned; the event is logged as approve-unchanged [approve unchanged] |
| AC-40 | a draft in review | the teacher edits one comment and deletes another | the returned feedback shows the edited comment with an edited mark and not the deleted one; logged as edited [edit draft] |
| AC-41 | a draft comment | the teacher presses Dismiss and picks a reason | the comment is greyed and tagged with the reason, is not returned to the student, and the LO's pending criteria changes count rises by one [teacher corrections] |
| AC-42 | the review screen | the teacher adds a missed issue (passage, criterion, note) | a teacher-added comment with a flag verdict is appended and returned with the rest; pending changes count rises by one [teacher corrections] |
| AC-43 | pending criteria changes on an LO | the teacher approves them | the rubric becomes version n+1; the next generation uses it; comments already written keep version n [teacher corrections — phase 2] |
| AC-44 | a draft in review | the teacher presses Send back | the status is Sent Back, the student sees the submission returned for another submission in error tone, and no feedback is shown [reject] |
| AC-45 | a draft in review, due date not yet passed | the teacher presses Approve and return | it is returned now (early return); the student sees it returned [override] |
| AC-46 | a submission | a teacher looks for a late-accept action | none exists; the only way to accept a submission after the Due date is to give that student their own Due date in the LO's Edit dates dialog [override] |
| AC-47 | an LO with teacher review off | the due date passes | every draft is returned automatically; rows carry the Auto-returned chip in Submission Grading and on the Student Dashboard but not in the Group Dashboard matrix; the returned screen is titled "Feedback on your submission" with no teacher name and no note card [review off] |
| AC-48 | a review screen | the teacher presses Highlight for class with a reason | ★ shows before the ID in the tables with a Highlighted-only filter option, the ★ count appears in the Group Dashboard LO header, the reason appears under the LO on the Student Dashboard and as a ★ line in the student's teacher-note card [highlight] |
| AC-49 | the feature flag turned off mid-term | a teacher opens Submission Grading | drafts already generated are still reviewable and returnable; no new generation starts; the student upload entry point is hidden [disabled mid-term] |
| AC-108 | a submitted file of any accepted type | the teacher opens it on the review screen | the original file is shown as submitted, beside the comments, and can be downloaded [review] |

### C6.6 Resubmission

| # | Given | When | Then |
|---|---|---|---|
| AC-50 | a student who has submitted, before the Target deadline | they open the LO | they can replace the file, pages or text; the latest version is the one reviewed [formative loop] |
| AC-51 | a resubmission returned | the student opens it | the comment cards carry a fixed-since-last-time chip on the points resolved and a new-comment chip on the rest; the tables show the Resubmitted chip; 再提出 1回 sits under the submission date on the Student Dashboard [resubmission] |
| AC-52 | any Feedback LO | the teacher opens the Add LO dialog or the Settings tab | there is no resubmission switch and no resubmission date [resubmission; rule open, C10] |

### C6.7 Dashboards and exports

| # | Given | When | Then |
|---|---|---|---|
| AC-53 | an LO with no submissions | the teacher opens Submission Grading and the Topic Dashboard | counts read 0, settings are read-only, and no insight line is shown [first use] |
| AC-54 | a student with two versions, four chat questions and pre-check done | the teacher opens the Student Dashboard | the LO row shows the status, the versions line (latest version, time, questions, pre-check) and the flagged criteria [A1 events] |
| AC-55 | Submission Grading | the teacher picks Due this week | only submissions whose LO due date falls in the current week are listed, with a Due column [queue filter] |
| AC-56 | the export dialog | the teacher exports Results per criterion | one row per student × LO × version × criterion with verdict, comment and rubric version; the file is UTF-8 with BOM, CRLF, every field quoted, stamped with period, filters and rubric version, and ships with a data dictionary [C7 export module] |
| AC-57 | the export dialog | the teacher exports Chat and feedback | the columns are User ID / Student Name / Class / Title / Subject / Question / Chat, one row per thread, the AI's feedback as the first chat line, a student's image as its own line [C7 export module] |

### C6.8 Non-functional (to be confirmed by the Tech Lead)

| # | Given | When | Then |
|---|---|---|---|
| AC-58 | 150 students submitting in one class period | all submit within 10 minutes | every submission is accepted and every generation completes or reaches Failed within the C8 target; none is lost [C8] |
| AC-59 | a workbook of ~670 filled cells (the Kindai sample) | it is submitted | feedback returns within the C8 latency target; a workbook over the limits is rejected per AC-18 [limits] |

### C6.9 Total score after submission

| # | Given | When | Then |
|---|---|---|---|
| AC-76 | an LO with scoring on and the maximum left at its default of 100 | a submission's draft is generated | the draft carries one proposed total between 0 and 100; no criterion carries a value [total score] |
| AC-77 | a draft on the review screen | the teacher changes the total | the total is marked teacher-set and every comment is unchanged [total score] |
| AC-78 | a draft where the AI left the total empty | the teacher presses Approve and return | the return is refused and the empty total is pointed out; after a value is entered the return succeeds [total score] |
| AC-79 | a returned submission whose total the teacher changed | the log is read | the submission carries the proposed value, the final value and an edited flag set to true [total score; A1 event] |
| AC-80 | a returned, scored submission | the teacher edits the rubric | the returned score is unchanged [total score] |
| AC-94 | an LO with scoring on | the student asks for AI feedback on a draft before submitting | the feedback contains no score, grade or level [total score] |
| AC-95 | an LO with returned, scored submissions | the teacher exports results | each submission's row carries the final total and the maximum [total score; export module] |
| AC-96 | an LO with scoring on, one submission file and one rubric version | before UAT, the draft is generated 10 times for that same file | the spread of the proposed totals (lowest, highest, median) is measured and reported to the client; there is no pass or fail threshold, because a submission is scored once and the teacher sets the final score [total score; measurement, not a gate] |
| AC-100 | an LO with teacher review off | the teacher opens the Add LO dialog or the Settings tab | the Scoring switch is off and cannot be turned on; turning teacher review off on an LO with scoring on turns scoring off [total score] |
| AC-101 | a returned, scored submission | the student opens the returned feedback | the total and the maximum are shown with the feedback; before return the student sees no score on any screen [total score] |
| AC-102 | a student who asked for feedback on a draft twice and replaced the file once | the work is submitted to the teacher | one total is proposed, for the final submission only; no draft and no earlier version carries a total [total score] |

**Still owed before QA writes the plan:** the latency and throughput targets confirmed by the Tech Lead (AC-58, AC-59).

## C7. Integration and technical specs

- **Systems:** LMS (LO submission flow; book, chapter, topic, LO), learner app and learner web (To-do, submission, result), Back Office (LO set-up, Submission Grading, dashboards), the AI Grading reading path for photographed pages.
- **Export module:** one module, three shapes — (1) chat and feedback, one row per thread; (2) results, one row per student × LO × version × criterion with verdict, comment and rubric version, and the total score where scored; (3) usage, the A1 events per student and per class. UTF-8 with BOM, CRLF, every field quoted, stamped with period, filters and rubric version, with a data dictionary.
- **Feature control:** Tenant-level flag for the AI Feedback LO type; name to be registered by Luis Carlo Israel.
- **Not defined yet:** data flow; state fields (submission, assessment and approval status, rubric version); auth for universities.
- **Not this PRD's:** the engine contract with AI Grading and AI Marking.

## C8. Non-functional requirements (targets decided 6 Nov; Tech Lead validation not obtained)

- Feedback on a submission or a draft returns within **60 seconds at p95**.
- **150 students submitting at once** are absorbed with no loss. Next year's cohort is about 270 to 280.
- Cost at or under **¥50 per generation**.
- Reference from the trial: submissions peak the evening before a deadline; in early December the median was about 55 seconds, about 34 to 43 seconds after a model change. [Kindai requirements sheet No. 11]

## C9. Localization and design

- Japanese and English for every string; student-facing copy never says "AI" for the returned feedback.
- Figma is the design reference and should reflect the designs and use cases in this PRD. The prototype illustrates the same flows.

## C10. Open points

| # | Open point | Owner |
|---|---|---|
| 1 | Latency for long documents and for decks with speaker notes, against the 60-second target | Tech Lead |

**Closed on 10 Dec (PM):** Scoring is on by default for a new LO; the maximum score is 100 by default; the student sees the total only with the returned feedback; no scoring when teacher review is off; scoring is on the final submission only; submitting again after return is next phase; the chat step is not hideable; a failed draft check says "Please try again"; speaker notes are read; the original file is viewable on the review screen; no length limit; typed questions stop at the Due date; Excel feedback names the sheet; no tolerance on the proposed total, since a submission is scored once (AC-96 is a measurement reported to the client).

## C11. Kept in view — Kindai Correspondence Education Division (teacher-only import mode)

Not in this release and not scheduled. Kept here so the work is not lost if the Correspondence Division's contract goes ahead.

- **Who asked.** Kindai University's Correspondence Education Division, a different part of Kindai from the Faculty of Applied Sociology that this PRD's rollout serves. Its trial specification asks for help reviewing imported reports: about 62,000 reports a year across 156 faculty, about 10 minutes per report today. [working source 1.2, 1.9]
- **What it is.** Staff import a batch of reports collected in the university's own system; the AI checks each against the rubric; the teacher reviews the findings and copies a plain-text comment to paste back into that system. Nothing reaches students through Manabie.
- **How it differs from this PRD.** No student submission, no feedback before submission, no return to the student, no score.
- **Status.** Contract pending. Scope to be re-read with the client before any commitment.

Acceptance criteria as drafted on 6 Nov, kept with their numbers:

| # | Given | When | Then |
|---|---|---|---|
| AC-70 | a ZIP of 50 reports and a CSV keyed by external ID | staff import them into a named batch | 50 reports are listed with their external ID, submission time and return due date; names and student numbers are absent; the AI check starts without a further action [import] |
| AC-71 | a batch with one corrupt file | the import finishes | the unreadable file is listed by name; the other 49 reach the queue [unreadable] |
| AC-72 | the queue | the teacher picks Due this week | only reports whose return due date falls this week are listed, in due order [due-date queue] |
| AC-73 | a reviewed report with one comment dismissed | the teacher presses Copy comments as plain text | the clipboard holds the kept comments numbered by question, with no markup, no symbols and no mention of AI; the copy is logged as copied-as-is [comment draft] |
| AC-74 | a copied draft the teacher edited before pasting | the next copy | the log records edited-first [comment draft; A1 event] |
| AC-75 | a report with a past grade and comment imported | the teacher opens it | the past grade and comment are visible as context and the AI's draft is generated with them available [past submissions as input] |

## C12. Kept in view — Score per criterion

Not in this release and not scheduled. This release carries one total score after submission (C3, C6.9).

- **What it is.** With scoring on, the AI proposes a value for each rubric criterion, the teacher edits the values, and the total is the sum.
- **History.** Decided 18 Nov, when the no-score rule was reversed. Replaced on 10 Dec by one total score, after the Kindai full-rollout requirements sheet (No. 1) asked only for a grade after submission. Moved from withdrawn to kept in view on 10 Dec (PM).
- **What it would need before any commitment.** A scale per criterion at set-up (points or bands), whether the student sees the value per criterion, and the per-criterion columns in the results export.

Acceptance criteria as drafted on 18 Nov. Their numbers, AC-76 to AC-80, now belong to the total-score criteria in C6.9, so they are listed here without numbers:

| Given | When | Then |
|---|---|---|
| an LO with scoring on and a scale on every criterion | a submission's draft is generated | each criterion has a proposed value within its scale and the total equals the sum of the criterion values |
| a draft on the review screen | the teacher changes one criterion's value | the total recalculates without a reload, the criterion is marked teacher-set and its comment is unchanged |
| a draft where the AI left one criterion without a value | the teacher presses Approve and return | the return is refused and the empty criterion is pointed out; after a value is entered the return succeeds |
| a returned submission where the teacher changed two of six values | the log is read | all six criteria carry the proposed value, the final value and an edited flag, true for exactly two |
| a returned, scored submission | the teacher edits the rubric | the returned scores are unchanged |

---

# D. Readiness gate

- [ ] Tech Lead named; T-shirt size obtained
- [ ] C8 targets validated by the Tech Lead
- [x] Scoring rules decided (10 Dec)
- [ ] Figma checked against this PRD's rulings of 10 Dec (total score, original file on the review screen, question box closing at the Due date)
- [ ] Biz sign-off recorded (Takuya Homma)
- [ ] Feature flag registered
- [x] Every Section 1 line has a source
- [x] Nothing on the unconfirmed list is used as a requirement

**Verdict: not ready for sprint planning.**

---

# E. Delivery record

## E1. Classification

| Field | Value |
|---|---|
| Product Area | AI Feedback |
| Product Manager / Biz Owner / Tech Owner | James Sim / Takuya Homma / to be confirmed |
| Partner Name | Kindai (Faculty of Applied Sociology); built general |
| Project Type | Core feature |
| Affected Area | Learner App · Learner Web · Back Office · API/CSV |
| T-Shirt size | Not obtained |

## E2. Rollout and availability

| Field | Value |
|---|---|
| Feature flag | One flag enabling the AI Feedback LO type; name to be registered (proposed `ai_feedback_lo`) |
| Preproduction tenants | All |
| Production tenants | `kindai-demo` and `aidemo2` first; elsewhere off until the tenant asks |
| Target release | Pre-production 25 Jan 2027; production 22 Feb 2027 |
| Flag default at release | Off |

**Project task for Kindai.** Migrate the trial's feedback history and usage data to the full version by script when Kindai moves over (Kindai stays on the trial version until 28 Jan 2027). Owner and date to be set with the Kindai project plan.

## E3. Release note copy

| Field | Value |
|---|---|
| Title | AI Feedback learning objective — feedback on submitted work, reviewed by the teacher |
| Category | 新機能 (new feature) |
| Internal description (EN) | • A new learning objective type, AI Feedback: the teacher uploads the material, the AI writes the rubric and the teacher edits it. • Students submit files or photos, can ask the AI a question and get AI feedback on a draft before submitting. • The teacher reviews, edits and returns feedback per criterion, with one total score where scoring is on. • Submission Grading, the dashboards and three CSV exports carry the record. |
| Internal description (JP) | To be rewritten: the current draft still mentions typed answers and "no score" |
| External description (JP) | 提出した課題に対して、評価項目ごとのフィードバックが返ってきます。締切までは下書きへのフィードバックを何度でも受けられ、返却されるフィードバックは先生が確認したものです。 |
| Point of contact | James Sim |

## E4. Dogfooding brief

- **Dogfoodable internally:** yes, on preprod with the synthetic Kindai course.
- **Things to try:** (1) Add an AI Feedback LO, attach the brief, Generate, rename one criterion and add one, Regenerate, and check both changes are still there. (2) As a student on the web, upload an Excel file, ask for feedback on the draft twice, then submit; check the teacher's Student Dashboard shows 2 draft checks. (3) As the teacher, dismiss one comment as "Too strict", add a missed issue, change the total score, approve and return; check the student sees the note and not the dismissed comment.
- **Which team:** PS, JP sales, the PM.
- **What "wrong" looks like:** a comment tagged with the wrong criterion; a criterion with no verdict; a score on feedback before submission; an answer given in a comment or the chat; the word AI on the returned screen; a draft check counted as a submission.
- **Ready by:** one week before production; tell PS and JP sales, and Hinano Matsushita for Kindai.

## E5. Wiring

- [x] Jira initiative: PBT-4075
- [ ] PRD URL on the Jira item
- [ ] Page label: `prd-draft`
- [x] Figma linked for the student flow, manual review, dashboards and course set-up
- [ ] At least one LT link before Ready for Development
