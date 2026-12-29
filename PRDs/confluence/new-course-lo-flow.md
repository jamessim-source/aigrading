| Field | Value |
|---|---|
| **Status** | Draft — Phase 1 in detailing; Phase 2 scope not written |
| **Version** | 2026-12-29 |
| **Product Manager** | James Sim |
| **Biz Owner** | To be confirmed |
| **Tech Owner** | To be confirmed |
| **Product Area** | LMS |
| **Partner / market** | Phase 1: AI Feedback tenants (Kindai first). Phase 2: all LMS clients |
| **Jira** | [PBT-4464](https://manabie.atlassian.net/browse/PBT-4464) initiative · [PBT-4465](https://manabie.atlassian.net/browse/PBT-4465) Phase 1 · [PBT-4466](https://manabie.atlassian.net/browse/PBT-4466) Phase 2 |
| **Related PRD** | AI Feedback LO v2 ([PBT-4075](https://manabie.atlassian.net/browse/PBT-4075)): the Feedback LO that is the first LO type set up through this flow |
| **Prototype** | https://claude.ai/artifact/FYtGUxxHgPhzWnENGtgLmE — boards N1 to N6 (course flow) and H1 (hierarchy of dates) |
| **Figma** | [AI Feedback LO, 0→1 flow · Professor creates a course syllabus from scratch](https://www.figma.com/design/QATuJcP6YV4oQxzljz5ZUc/AI-Feedback-LO?node-id=566-1285) (30 Back Office screens) |
| **Target release** | Phase 1: pre-production 25 Jan 2027, production 22 Feb 2027. Phase 2: development Q2–Q3 2027, migration targeted April 2028 |

## 0. Summary

Today a teacher sets up learning across several menus: the book, the course, the study plan and the students. This PRD puts it in one flow on the course page: the course's **syllabus** (chapter, topic, LO), **LO dates** with overrides for a class or a student, and **classes**, which group the students of a course. Joining a class by code or QR is kept in view for Phase 2.

It ships in two phases. **Phase 1** is for AI Feedback tenants only and runs beside the existing book and study plan flows, which are not changed. **Phase 2** merges this flow with the study plan flow into one flow for every client and migrates existing clients.

---

# 1. Background and client context

Not binding. Nothing in this section is a requirement.

## 1.1 Confirmed

- **Who it is for first.** Individual teachers, starting with universities: a professor and one or two teaching assistants who create their own material and manage their own course. The current flows are spread over many menus, which this persona will not learn. [James Sim, feedback meeting 8 Dec]
- **Not only universities.** Vocational schools (Aso), group-teaching jukus and AIC's high-school brand also have teachers managing their own courses; PS asked for one general concept instead of several ways to build a book and set dates. [Mina Aoki, 8 Dec]
- **Date layers that exist today.** [Luis Carlo Israel, Slack 1 Dec; study plan PRDs read 30 Nov; PM corrections 2 Dec]
    - The **course** has a Start and End date; outside them the course and all its LOs are hidden. JPREP uses this for terms. **PM correction, 17 Dec:** these are the dates of the **student's course enrolment**, set for each student, not one pair for the course.
    - **LO availability** (book flow) is set per course per book and only shows or hides an LO in a date range. Jukus use it for group teaching.
    - **LO publish** (Book Management): an LO is published now or at a set date, and students do not see it until then. [PM, 17 Dec, comment on board H1]
    - **Study plan item dates** (study plan flow): Start Date and Due Date are when the student can open and submit; outside them the LO stays visible but cannot be opened. Target Deadline is a soft date between the two and is in production. Each student has their own copy of the item's dates. Remote schools use this.
    - A **class** exists but carries no dates. Few partners use classes (Renseikai is one).
- **The overlap with study plans.** Study plan dates sit on the study plan item, a group of LOs that is in practice the topic, with a master setting; this flow puts dates on the single LO per course with no master setting. Each has something the other lacks. [Bunsuke Itamura, 8 Dec]
- **Why LO-level dates matter to existing clients.** Remote schools that wanted a Target Deadline per LO have already split their books to one LO per topic (Human Campus and others). [Mina Aoki, 8 Dec]
- **Agreed on 8 Dec.** Release the new flow beside the study plan flow to meet the Kindai date. Do not leave two flows indefinitely: design the merged end state, work back from it, and keep a real schedule. Phase 1 is knowingly a part of the end state. [Bunsuke Itamura, James Sim]
- **Timing stated.** Pre-production 25 Jan 2027; production by end of February, because Kindai sets up in March and students start in April. Merging cannot reach the remote schools launching in April 2027 (production set-up and API testing already done), so the realistic migration date is April 2028, never mid academic year. [Hinano Matsushita, Bunsuke Itamura, James Sim, 8 Dec]
- **Learner app structure.** The learner app relies on chapter → topic → LO and is not changed. [James Sim, Qisheng Zhang, Diem Quynh Vu, 8 Dec]
- **Reference products.** Moodle and Canvas both use three dates on an assignment (opens, soft deadline, hard close) with overrides per group or section and per student, and control visibility separately. Written from product knowledge, not re-checked against their documentation.

Sources: [feedback meeting notes and transcript, 8 Dec 2026](https://docs.google.com/document/d/1zLFcNHf4TbdYwtk-OkWqk2ppjQ_yUaUpfi1jRGhTKa4/edit); Weekly AI Direction Discussion, 3 Dec 2026; the Figma review of 4 Dec.

## 1.2 Stated but unconfirmed

| Item | Owner to confirm |
|---|---|
| LO dates can reuse the existing student-level dates instead of a new object | Tech Lead |
| The class in this flow is the class that exists today, and how the ERP lesson / classroom object that syncs dates to it relates | James Sim, Mina Aoki |
| Nothing changes for API and CSV integrations in Phase 1 | Luis Carlo Israel |
| Development of the merge fits Q2–Q3 2027 | James Sim, Luis Carlo Israel |

---

# Part A — Business

Drafted from the PM's statements in the 8 Dec meeting and the decisions of 30 Nov to 10 Dec. To be confirmed by the PM.

## A1. Business goal and outcome metric

**Business outcome:** a teacher can set up and run a course without Manabie's help, so that university and other teacher-managed accounts can go live and expand without PS doing the set-up.

**Primary metric:** not set. Candidate: share of courses on Phase 1 tenants created and published by the teacher with no PS or tech intervention. Target and timeframe to be set by the PM.

**Tracking the product must log:** who created the course, syllabus and each LO (teacher or staff); time from course creation to first published LO; number of LOs with a class or student date override.

## A2. Scope of applicability

- **General capability, released by tenant.** Phase 1 is limited to AI Feedback tenants by a flag. Phase 2 is for every client.
- **Nothing is overridden for existing clients** (PM, 2 Dec): the new hierarchy works on top of the existing ones in Phase 1.

## A3. Business rules owned by Biz

- Which segment PS recommends which flow to, between Phase 1 and the migration. Owner: Mina Aoki. Not decided.
- Biz sign-off owner: to be named.

---

# Part B — Problem

Drafted from the 8 Dec meeting. To be confirmed by the PM.

## B1. Problem statement

**Core job: set up a course's assignments and their dates for my students.**

As a teacher who manages my own course, I want to build the course's content, set when each item opens and closes, and get my students in, in one place, so that I can run the course without learning several menus or asking for help.

## B2. Desired outcomes

- Minimise the time it takes a teacher to go from an empty course to a published LO that students can open.
- Minimise the number of places a teacher must visit to change one LO's dates for one class or one student.
- Minimise the teacher's work to get a class of students into a course.

## B3. Current situation and pain

| Step | Today | Where it breaks |
|---|---|---|
| Create content | Book Management, a separate menu; only Content Manager can create content | A professor cannot create their own; the book is a shared object, not the teacher's |
| Attach to a course | Link the book to the course | A second place |
| Set dates | LO availability per course per book, or a study plan with item dates in the study plan settings | A third place; dates sit on a group of LOs, so a date per LO needs one LO per topic |
| Different dates for a group | Not possible for a class; per student only in the study plan | Duplicate the LO, or edit students one by one |
| Get students in | Staff enrol students in the course | The teacher depends on staff or CSV |

## B4. Who is affected

| Persona | Role | What they judge success by |
|---|---|---|
| Professor / individual teacher (with TAs) | Executor | Set-up done alone, in one place |
| Student | Member of a course and class | Sees the right dates |
| PS (Manabie) | Supports set-up today | Fewer set-ups done on the client's behalf; one flow to train |
| Remote school and juku operations (Phase 2) | Executor at scale | A master setting across many courses is kept |
| Faculty or school (buyer) | Buyer | Courses go live on time without extra service cost |

## B5. Evidence

- **Moderate.** One client's trial (Kindai) was set up by Manabie's tech team by CSV, not by the professor. PS reports the same teacher-managed pattern at Aso, group-teaching jukus and AIC's high-school brand. Remote schools have reshaped their books to get per-LO deadlines.
- **Thin.** No teacher has used the new flow yet; the design has been reviewed internally only.

---

# Part C — Solution

## C1. Solution summary

On the course page a teacher builds or links a **syllabus**, adds LOs of any type in one dialog with their dates and settings, groups students into optional **classes**, and gives a class or a student different dates for an LO where needed.

## C2. Scope and phasing

**Phase 1 — AI Feedback tenants (PBT-4465).** Independently useful: a professor can set up and run a course alone.

In scope:

- **Syllabus on the course page.** The course's book shown as Syllabus (chapter → topic → LO). Create one, or link an existing one. A course may hold several syllabuses.
- **Add LO in one dialog** from the syllabus tree: LO type, name, description, dates, settings. All LO types are listed in one view.
- **LO dates per course:** Start date, Target deadline, Due date; all optional.
- **Overrides per LO** for one class and for one student.
- **LO availability** unchanged, and ranked in the same hierarchy.
- **Classes**, optional, inside a course; the teacher adds existing students of the school to a class.
- **Permissions** for a teacher to manage their own course, syllabus and classes.
- **Learner side:** the existing book flow; no separate entry point.

Out of scope in Phase 1:

- Any change to the study plan flow, study plan item dates or their master setting.
- A master setting for LO dates across many courses.
- Joining a course and class by join code or QR code: kept in view for Phase 2 (PM, 29 Dec).
- Assigning an LO to only some classes.
- Automatic late penalties.
- Migrating any existing client.
- Bulk creation by CSV ([PBT-4481](https://manabie.atlassian.net/browse/PBT-4481)).

**Phase 2 — all clients, merged with the study plan flow (PBT-4466).** Scope not written. It is written after the end state is decided (C10). What the merged flow has to keep from each side:

| From the study plan flow | From this flow |
|---|---|
| Master setting: one set-up applied to many courses | Everything on the course page, in one flow |
| Dates on a group of LOs (the study plan item) | Dates on the single LO, including a Target deadline per LO |
| The study plan pattern; a student-level copy of dates, editable per student | Class overrides per LO (the equivalent of the study plan pattern; PM, 17 Dec) and student overrides per LO |
| LO and item dependency (in development) | Classes with join code / QR code |

## C3. Business logic and behaviour rules (Phase 1)

### The hierarchy of dates (board H1)

| Level | Dates | What it decides | Status |
|---|---|---|---|
| 1. **Course** | Student's course enrolment: Start date · End date, per student | The outer window for that student. Outside it the student does not see the course or its LOs. Nothing below can open earlier or close later for them | Exists today, unchanged |
| 2. **LO — visibility** | Publish: now or at a set date (Book Management) · LO availability: Start · End, per course per book | Whether the student sees the LO at all. An LO is hidden until it is published, at once or at the set date. Outside the LO availability range the LO is hidden, whatever its other dates say. Optional: with none set the LO is visible for the whole course period. Set for the LO only; no class or student version | Exists today, unchanged |
| 3. **LO — open and submit** | Start date · Target deadline · Due date, per course per book | Between Start date and Due date the student can open and submit. Outside it the LO is still visible but cannot be opened or submitted. Work after the Target deadline is accepted and shown late | New |
| 4. **Class** | Override per LO | A class may have different open-and-submit dates for one LO. The equivalent of the study plan pattern in the study plan flow (PM, 17 Dec) | New |
| 5. **Student** | Override per LO | One student's own open-and-submit dates for one LO | New |

**What a student gets**

1. Can the student see the LO? Only inside the student's course enrolment Start–End, only once the LO is published (now, or from its publish date), and, if LO availability is set, only inside its range.
2. Can the student open and submit it? By the student's own dates for the LO if they have them; else their class's dates for the LO; else the LO's dates.
3. A hidden LO cannot be opened, so visibility always wins. An extension past the end of LO availability or of the student's course enrolment needs that date moved too.

### Rules

| Scenario / state | Expected behaviour | Notes |
|---|---|---|
| **New course** | Opens on its Syllabus tab, empty, with Add syllabus. Nothing is created automatically | Open: a default chapter and topic so a teacher who does not use them never names one (C10) |
| **Syllabus** | The tree chapter → topic → LO shown inside the course, with each LO's dates, completion and average score. Create a syllabus or link an existing one; several per course | Open: whether a linked syllabus has its own LO dates per course (C10) |
| **Add LO** | One dialog from a topic row: LO type, name, description, dates, settings. Confirm creates the LO **Unpublished**; Publish is a separate action | The LO type cannot be changed afterwards |
| **LO with no dates** | Published with no dates: it can be opened from publication and does not close until a Due date is set | All three dates are optional |
| **Date validation** | A Due date before the Start date is refused; a Target deadline outside the dates that are set is refused; an LO date outside the course period is refused, naming the course period | |
| **Before the Start date** | The LO is listed with its Start date and cannot be opened | Hidden only by LO availability or the course period |
| **After the Target deadline, before the Due date** | Submission is accepted and marked late in the teacher's tables | No automatic penalty |
| **After the Due date** | The LO stays visible; opening and submitting are closed | The only way in is a student's own later Due date |
| **Dates per course** | LO dates belong to the course. A syllabus reused by another course has its own set of dates there | |
| **Class override** | In the LO's Edit dates dialog, a switch per class gives that class its own dates for this LO | |
| **Student override** | In the same dialog, a student is added with their own dates for this LO | Open: whether a student's dates may be earlier as well as later (C10) |
| **LO dates edited for everyone** | A class or student that already has its own dates for the LO keeps them | |
| **Editing dates in bulk** | On the Syllabus tab, Edit dates turns the date columns into inputs for every LO. "Show dates for" switches the columns to the dates one class actually has | |
| **Classes are optional** | A course with no classes uses the usual course enrolment. In a course with classes, a student in none of them is Unassigned and gets the LO's dates | |
| **Adding students to a class** | The teacher adds students to a class by picking existing students of the school; they get that class's dates | Joining by join code or QR code is kept in view for Phase 2 (PM, 29 Dec) |
| **Student and teacher accounts** | Created by Manabie by bulk import from the client's list (for Kindai, with university emails) before the teacher adds students. The teacher does not create accounts | PM, 29 Dec |
| **Every student gets every LO** | All students of the course get every LO of its syllabus | Assigning to one class only is not in Phase 1 |
| **Existing clients** | Nothing changes: course dates, LO availability and study plan dates work as they do today | The flag is off for them |
| **Study plan dates on the same LO** | Not supported in Phase 1: a tenant uses this flow or the study plan flow for a course, not both on one LO | The two merge in Phase 2 |

**Edge-case checklist**

- [x] Empty and first-use state (empty course, course with no classes, LO with no dates)
- [x] Every date state: before Start · open · late · closed · hidden
- [x] Manual override: class and student dates
- [ ] **Concurrency** — two teachers editing the same LO's dates — not defined
- [ ] **Removing a class or moving a student between classes** with overrides in place — not defined
- [x] Configurable versus hard-coded: the flow is enabled per tenant; no numeric limits in this PRD

## C4. User journeys

Prototype boards, in Japanese and English.

- **N1 — empty course.** Syllabus tab with Add syllabus.
- **N2 — syllabus.** The tree with the three date columns; Edit dates; Show dates for a class; the course period beside the title, editable.
- **N3 — Add LO.** One dialog: type, name, description, dates, settings.
- **N4 — an LO.** Its dates, counts, and the student list with class, status, submitted time, score and the dates each student actually has; Edit dates with the Everyone / class / student sections.
- **N5 — classes.** The course's classes with student count; add class. The join code and Share QR code on the board are Phase 2.
- **N6 — student joins.** Phase 2: scan or enter the code, confirm, and land in the course.
- **H1 — hierarchy of dates.** Today, proposed, and Moodle and Canvas for comparison.

The Figma file has 30 Back Office screens for the same flow. Differences already ruled on (4 Dec): dates optional; classes optional; nothing auto-created; several syllabuses and linking allowed; adding existing students allowed.

## C5. Terminology

| Term | Definition | Aligns with |
|---|---|---|
| **Syllabus** | The course's book as shown on the course page: chapter → topic → LO | "Book" in Book Management; same back end |
| **Course period** | The Start and End date of a student's enrolment in the course; each student has their own (PM, 17 Dec) | Existing student course enrolment dates |
| **LO availability** | The date range in which an LO is visible to students, per course per book | Existing, unchanged |
| **Start date** | From when the student can open and submit the LO | Study plan item Start Date |
| **Target deadline** | The date students are asked to submit by; later work is accepted and marked late | Study plan Target Deadline; Moodle "Due date" |
| **Due date** | When opening and submitting close | Study plan item Due Date; Moodle "Cut-off date" |
| **Class** | An optional group of students inside one course; holds no content | Moodle group; Canvas section |
| **Override** | A class's or a student's own dates for one LO | Moodle group / user override |

## C6. Acceptance criteria (Phase 1)

| # | Given | When | Then |
|---|---|---|---|
| AC-81 | an LO whose Start date is in the future, visible under the course period and LO availability | a student of the course opens To-do and the course | the LO is listed with its Start date and cannot be opened; it can be opened from the Start date [dates: open and submit] |
| AC-82 | an LO past its Target deadline and before its Due date | a student submits | the submission is accepted and marked late in the teacher's tables [dates] |
| AC-83 | an LO past its Due date | a student opens it | no submit action is offered; a student with their own later Due date can still submit [dates; manual override] |
| AC-84 | an LO where the Friday class has its own Target deadline and Due date | a Friday-class student and a Thursday-class student open it | each sees the dates of their own class; the Thursday student sees the LO's dates [dates; classes] |
| AC-85 | a student with their own dates for an LO, in a class that also has its own | the student opens the LO | the student's own dates apply [dates] |
| AC-86 | the LO's dates are edited for everyone | a class and a student already have their own dates for it | their own dates do not change [dates] |
| AC-88 | a course with no classes | the teacher opens the Students tab | students are listed and can be added from the school; every student gets the LO's default dates [classes and joining] |
| AC-89 | a student whose course enrolment End date has passed, or whose enrolment Start date is in the future | the student opens the app | the course and its LOs are not shown, whatever the LOs' own dates [dates: course period] |
| AC-90 | the Add LO or Edit dates dialog | the teacher enters an LO date before the course's Start date or after its End date | the dialog refuses it and names the course period [dates: course period] |
| AC-91 | an LO whose LO availability ended on 15 Nov and whose Due date is 20 Nov | a student opens the course on 17 Nov | the LO is not shown, so it cannot be opened or submitted; a student with their own Due date of 25 Nov does not see it either [dates: visibility] |
| AC-98 | an LO with no LO availability set, in a course inside its period | a student opens the course | the LO is listed whatever its Start date and Due date [dates: visibility] |
| AC-99 | a tenant with the flag off | a teacher opens Course Management and a student opens a course | the course page, LO availability, study plan dates and the CSV imports behave as they do today [existing clients] |

Changed from the criteria as first written in PBT-4075: **AC-81** (an LO before its Start date is listed and cannot be opened; it was "not shown") and **AC-91** (LO availability hides the LO; the earlier rule that study plan dates and LO dates both apply was withdrawn on 9 Dec). **AC-98** and **AC-99** are new. All four follow the hierarchy of dates as revised on 9 Dec and are to be confirmed by the PM. **AC-87** (joining a class by code) was removed on 29 Dec, when joining by code or QR moved to Phase 2 (PM).

Criteria for publishing an LO and for the Add LO dialog's date fields (AC-8 to AC-11), and for a passed Due date and a student's own Due date (AC-23, AC-24), are in the AI Feedback LO v2 PRD.

## C7. Integration and technical specs

- **Systems:** Back Office (Course Management), LMS (book, course–book link, LO availability, course enrolment, class), learner app and learner web (course, LO list, To-do).
- **Storage of LO dates:** not decided — a new date object on the course's LO, or the existing student-level dates reused. Tech Lead.
- **CSV and API:** three CSVs exist today (course, book structure, course–book link). Phase 1 must leave them and the API unchanged for existing clients; to be confirmed.
- **Roles:** only Content Manager can create content today; a teacher needs permission to create and manage their own course's syllabus and classes. Role design not written.
- **Feature control:** Tenant-level flag; name to be registered by Luis Carlo Israel.
- **ERP:** a lesson / classroom object syncs start and end dates to the class for ERP clients; its relation to this class is to be looked into.

## C8. Non-functional requirements

None stated. To be raised with the Tech Lead: the cost of resolving a student's dates (student → class → LO → availability → course) on the To-do and course list at the size of a remote school.

## C9. Localization and design

- Japanese and English for every string.
- Design changes owed in Figma: no default Chapter 1; link an existing syllabus; LO availability beside the three dates.

## C10. Open questions

| # | Question | Owner |
|---|---|---|
| 1 | **End state of the merged flow** (Phase 2): master setting, dates on a group of LOs versus one LO, whether study plan item dates are retired. Raised with Koki on 10 Dec | James Sim, Bunsuke Itamura |
| 2 | Where LO dates are stored | Tech Lead |
| 3 | How this class relates to today's class and the ERP lesson / classroom object | James Sim, Mina Aoki |
| 4 | A default chapter and topic, created so the learner app's structure holds when the teacher does not use them | James Sim, Qisheng Zhang |
| 5 | Phase 2 — joining by code: the enrolment's start and end dates; how long a code is valid | Koki Misawa |
| 6 | Linked and multiple syllabuses: how they appear; whether a linked syllabus has its own LO dates per course | James Sim |
| 7 | Whether a student's dates may be earlier as well as later; the word "extension" | James Sim |
| 8 | Which Add LO settings are collapsed under more options | James Sim |
| 9 | LO and item dependency being built in the study plan flow: whether and when this flow carries it | Diem Quynh Vu |
| 10 | Which flow PS recommends to which segment until the merge, and a partner that wants both | Mina Aoki |
| 11 | The teacher role and its permissions | James Sim |
| 12 | Flag name and level | Luis Carlo Israel |
| 13 | Whether the under-course class works for jukus | James Sim |
| 14 | **Course period is per student (PM, 17 Dec).** (a) The LO date check against the course period (C3 date validation, AC-90) has no single period to check against: drop it, or check something else? (b) Are the enrolment dates required, and what does a student see when they are empty? (c) Does production also hold a Start and End date on the course itself, and does it hide anything? Raised by Huu Pham on 15 Dec | James Sim, Tech Lead |

---

# D. Readiness gate

- [ ] Parts A and B confirmed by the PM; primary metric set
- [ ] Biz Owner and Tech Lead named; T-shirt size obtained
- [ ] Open questions 2, 3, 4 and 11 closed (they change the build)
- [ ] The two undefined edge cases in C3 closed
- [ ] API and CSV impact confirmed
- [ ] Figma updated for the 4 Dec rulings and LO availability
- [ ] Feature flag registered
- [x] Every Section 1 line has a source

**Verdict: not ready for sprint planning.**

---

# E. Delivery record (Phase 1)

## E1. Classification

| Field | Value |
|---|---|
| Product Area | LMS |
| Product Manager / Biz Owner / Tech Owner | James Sim / to be confirmed / to be confirmed |
| Partner Name | Kindai first; AI Feedback tenants |
| Project Type | Core feature |
| Affected Area | Back Office · Learner App · Learner Web |
| T-Shirt size | Not obtained |

## E2. Rollout and availability

| Field | Value |
|---|---|
| Feature flag | To be registered; limits Phase 1 to AI Feedback tenants |
| Preproduction tenants | To be decided |
| Production tenants | AI Feedback tenants (`kindai-demo`, `aidemo2`) first |
| Target release | Pre-production 25 Jan 2027; production 22 Feb 2027 |
| Flag default at release | Off |

## E3. Release note copy

| Field | Value |
|---|---|
| Title | Set up a course in one place: syllabus, LO dates and classes |
| Category | 新機能 (new feature) |
| Internal description (EN) | • On the course page a teacher builds or links a syllabus and adds LOs with their dates in one dialog. • Each LO has a Start date, a Target deadline and a Due date; a class or a student can have different dates for one LO. • The teacher groups students into classes. • For AI Feedback tenants only; nothing changes for other clients. |
| Internal description (JP) | To be written |
| External description (JP) | To be written |
| Point of contact | James Sim |

## E4. Dogfooding brief

- **Dogfoodable internally:** yes, on preprod.
- **Things to try:** (1) Open a new course, add a syllabus, add an LO with a Target deadline and a Due date, publish it. (2) Create two classes, give one a later Due date for that LO, add a student to each class and check each sees their class's dates. (3) Give one student their own Due date after the LO has closed and check only that student can submit.
- **Which team:** PS, the PM, QA.
- **What "wrong" looks like:** a student seeing another class's dates; an LO open outside the course period; an existing tenant's course or study plan behaving differently.
- **Ready by:** one week before production; tell PS.

## E5. Wiring

- [x] Jira: PBT-4464, PBT-4465, PBT-4466
- [ ] PRD URL on the Jira items
- [ ] Page label: `prd-draft`
- [ ] Design link updated in Jira after the Figma changes
