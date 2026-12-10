# P3 — Scope inventory and feedback response

**Prepared for Ahmed Neematallah (Person 1), CS 3354 TaskTrack, Fall 2026.**
Repository: <https://github.com/ahneematallah-boop/TaskTrack-CS3354>
Audited baseline: `fe7bb6e020fbcebd7cabdb64dc94674aedbc377a`, December 4, 2026 CT.
This is a P3 report inclusion candidate, not a replacement for the required team PDF. Recheck against final main before submission.

## Scope and delivery status

TaskTrack is a local, single-user browser application for manually tracking courses, assignments, quizzes and exams. HTML/CSS/JS communicates with Flask via the local proxy; SQLite stores courses and assignments. No login, cloud synchronization, LMS import, messaging, AI recommendations or native mobile app is included. There are six team members, correcting the five-member statement in P1. Account deferral is documented in README section 7; no privacy isolation between different users is claimed.

Status uses OK for implementation with relevant executed evidence at the stated layer, PARTIAL for incomplete coverage or an observed gap, NO EVIDENCE for an unmeasured claim, and NOT IMPLEMENTED for explicit deferral. API evidence does not establish browser behavior. Test names below are in `tests/test_backend.py`.

| Requirement | Delivery status | Code, acceptance oracle and evidence |
|---|---|---|
| FR-1.1 | NOT IMPLEMENTED | Registration/login deferred; no auth routes or password schema. |
| FR-1.2 | NOT IMPLEMENTED | Single shared local database; no multi-user isolation. |
| FR-2.1 | OK (API) | service.create_assignment; create valid task returns 201 and saved fields; test_persistence_across_app_restart. |
| FR-2.2 | OK (API) | assignment_values; title/course/date required, description optional; test_validation_does_not_create_partial_records and create helper. |
| FR-2.3 | PARTIAL | assignment_values rejects malformed inputs with 400 and field errors; validation test passes; browser field rendering unverified. |
| FR-2.4 | OK (API) | update_assignment preserves ID/status, rejects invalid edit; test_invalid_edit_keeps_original_and_valid_edit_retains_status; not every field individually asserted. |
| FR-2.5 | OK (API) | service.delete; confirmed delete returns 204 then 404; test_delete_confirmation_and_missing_record. |
| FR-2.6 | PARTIAL | API rejects absent confirmation; same test passes. app.js confirmDelete dialog/cancel not executed here. |
| FR-2.7 | OK (API) | SQLite reload; test_persistence_across_app_restart checks status/name/deadline after recreation. |
| FR-3.1 | OK (API) | assignments sorts by due_at, casefold title, ID; test_deadline_boundary_dst_and_title_tie_break checks tie; chronological ordering deserves separate assertion. |
| FR-3.2 | PARTIAL | app.js item renders title/course/date; visual result not reproduced. |
| FR-3.3 | PARTIAL | present computes overdue, item adds label/class; boundary test passes at API; visual result pending. |
| FR-3.4 | PARTIAL | openAssignment(edit) exposes details; no distinct read-only selection affordance; browser evidence pending. |
| FR-4.1 | OK (API) | set_status Completed; test_counts_reopen_and_filters verifies count change. |
| FR-4.2 | OK (API) | set_status Pending; same test verifies reopened overdue task. |
| FR-4.3 | PARTIAL | item uses done class/status label and Reopen control; visual check pending. |
| FR-4.4 | PARTIAL | dashboard recalculates after status; counts test passes; screen latency not measured. |
| FR-5.1 | OK (API) | existing course foreign key required; persistence and validation tests pass. |
| FR-5.2 | OK (API) | assignments(course_id) filters; counts/filter test checks empty other course; positive matching subset needs explicit assertion. |
| FR-5.3 | PARTIAL | create_course works from course form; assignment dialog directs user to Courses; no inline creation; browser check pending. |
| FR-5.4 | PARTIAL | renderCourseFilter populates options; positive browser selection unverified. |
| FR-6.1 | OK (API) | dashboard pending/completed/overdue counts; counts and empty dashboard tests pass. Pending includes overdue, so counts overlap. |
| FR-6.2 | OK (API) | present: strictly earlier deadline and Pending; boundary and counts tests pass, equality not overdue. |
| FR-6.3 | PARTIAL | dashboard buttons set filters and navigate; browser evidence pending. |
| FR-6.4 | PARTIAL | dashboard next_due returns first five pending sorted; empty result tested, non-empty ordering/limit not directly asserted. |
| NFR-1 | NO EVIDENCE | First-time student adds assignment unaided; needs actual novice task observation, not invented survey. |
| NFR-2 | NO EVIDENCE | Core actions reachable within two clicks from main screen; count actual interactions for each. |
| NFR-3 | NO EVIDENCE | Consistent labels, colors and layouts; needs screen inspection against specified checklist. |
| NFR-4 | OK (API) | Persistence, invalid-edit, safe deletion and rollback tests pass; no universal loss guarantee. |
| NFR-5 | PARTIAL | Deadline tie order tested; diverse deadlines/full UI order not fully demonstrated. |
| NFR-6 | PARTIAL | Storage failure returns 503 and keeps previous record; frontend status/delete error banner may be cleared by successful refresh. |
| NFR-7 | NO EVIDENCE | Target page/list <=3 seconds at 200 assignments; measure browser end-to-end, not suite duration. |
| NFR-8 | NO EVIDENCE | Target visible update <=1 second; measure from click to rendered state. |
| NFR-9 | NO EVIDENCE | Current Chrome, Firefox, Safari, Edge: record actual browser versions and outcomes. |
| NFR-10 | NO EVIDENCE | Phone/tablet/desktop responsive behavior; record viewport sizes and clipping checks. |
| NFR-11 | NOT IMPLEMENTED | Conditional password security inapplicable because accounts deferred. |
| NFR-12 | PARTIAL | Parameterized SQL, payload validation and textContent; security/error-envelope test passes; DOM injection test pending. |
| NFR-13 | PARTIAL | Layered code and API/setup docs exist; independent clean-clone verification pending. |
| NFR-14 | PARTIAL | Git PR history exists; each member must demonstrate substantive peer review before release. |

## Section 0.4 — Response to earlier feedback

| Earlier finding | P3 response and supporting evidence | Remaining action |
|---|---|---|
| P1: acceptance criteria not testable | Inventory above names concrete result/status and tests, including rollback and deadline equality. | Team test owner expands partitions and links final results. |
| P1: NFR thresholds insufficient | Preserve 3 s/200 assignment and 1 s targets; two-click rule and first-time unaided task. | Measure; do not infer performance from unit suite. |
| P1: weak stakeholder and feasibility evidence | Correct six-person team; document actual local stack and passing tests as technical feasibility evidence. | No stakeholder interviews established; identify student need as design assumption. |
| P1: team decision rules, milestones and risks | Recovery plan proposes owners, feature freeze, independent setup and timed demo. | Confirm assignments, record actual decisions/reviews, update deadline to Dec 11. |
| P1: optional account scope unclear | FR-1.1, FR-1.2 and NFR-11 explicitly NOT IMPLEMENTED, local single-user only. | Team confirms and uses same status everywhere. |
| P2: consolidated numbered report missing | Include this inventory and table in required P3 report; one PDF with repository URL and demo link if recorded. | Karim assembles 14–20 pages team content and checks template; do not claim this fragment is final report. |
| P2: baseline/report/tag and plan incomplete | Audit is pinned to full main SHA; pre-deadline PRs #3, #6, #8 exist per recovery plan. | Record actual final SHA, follow P3 release instructions; do not retroactively claim a P2 signed baseline/tag. |
| P2: detailed use cases, scenario tables, conceptual model, sequences and K1–K6 missing/incomplete | P2 use-case document exists (PR #2); P3 inventory connects its behavior to actual code/tests. P2 deliverable gaps acknowledged. | Do not rewrite or present historical P2 work as completed; retain known deviations and evidence. |
| P2: architecture quality scenarios, alternate styles, component/deployment, trust boundaries and mapping incomplete | Actual stack, scope and runtime behavior identified; existing architecture/API docs and implementation are evidence, not proof of P2 compliance. | Model owner reconciles current diagrams, deployment and timezone. |
| P2: incomplete ADRs, measured spike and traceability | Explicit account decision and evidence statuses; existing traceability checker passes 39 defined IDs. | No retrospective spike claim; traceability owner links actual code/tests and explains non-OK rows. |
| P2: production code/mockups were not a substitute for analysis | P3 now explicitly assesses working application and real testing; no reliance on P2 mockups as proof. | Capture actual browser demo and screenshots. |
| P2: individual peer-review evidence missing | Review candidate below contains a concrete defect and reproduction steps. | Ahmed must personally reproduce/review and record a genuine PR review; no fabricated authorship. |

## Verification and review candidate

Executed by AI assistant in a fresh clone of the audited main, using Python 3.12 and the pinned backend requirements: `python -m unittest discover -s tests -v` — 10 passed, 0 failed, 0.108 s. Expected SQLite errors during the rollback test are deliberate. See `ahmed-backend-verification.txt`. `python scripts/check_traceability.py` passed (39 IDs); this validates defined references, not coverage.

Review finding for frontend integration (app.js): setStatus and remove show a failure banner and then unconditionally call refresh; successful refresh clears the banner. Reproduce by forcing a status write failure or attempting to delete a course containing assignments, then observe whether the error remains visible. Expected: preserve error until dismissal or next intentional action; refresh only on success. Related NFR-6 and UC-02/UC-07. This is a static review finding, not an executed browser test.

Additional evidence defect: docs/screenshots is a regular one-byte file, not a directory; all eight screenshot links in frontend/README.md are broken. Existing images at other paths do not verify all eight cases. Replace the file with a directory only when genuine captures exist; do not fabricate captures.

## Individual evidence and AI disclosure (draft for Ahmed to verify)

Historical contribution: P1 problem/scope commit 23e12e8; P2 use-case commit 23f5850 and PR #2. P3 candidate: this inventory, feedback response and backend test transcript. No P3 remote commit or submitted peer review is claimed. Ahmed should verify the rows, run the test command personally, reconcile the final main SHA, and record actual commit/PR/review links and personal reflection.

AI log: December 4, ChatGPT (OpenAI), used to inspect source and prior recovery plan, draft this scope/feedback inventory, identify frontend evidence gaps and run the existing test suite. AI verified the backend test output and checked source paths. Human verification and acceptance remain pending; Ahmed must not identify AI-generated analysis as unaided personal work.

## Demo segment (Ahmed, approximately 2 minutes; adapt to actual final evidence)

My part is the scope inventory and response to our earlier feedback. In P1, I worked on the problem, stakeholders and scope, and in P2 I covered the use cases. For P3, the goal is to connect those requirements to what the application actually delivers. We kept the app local and single-user, so registration and private multi-user accounts are deferred rather than presented as finished. The inventory separates implemented API behavior from browser behavior that still needs verification. For example, the deadline test checks that a task is not overdue exactly at its deadline, and that it becomes overdue just after it. The persistence test recreates the app and checks that the saved assignment remains. Our earlier report lost credit because we did not assemble the evidence in the required format; this time the response table explains what was corrected, what evidence supports it, and what remains incomplete. Before we release, we need to check the inventory against the final commit and use real evidence for any remaining claims.

### Local P3 fix and regression result

The local candidate changes setStatus and remove to refresh only following success. `node --check frontend/app.js` passed; `node tests/p3_ahmed_actions.test.cjs` passed, with assertions for failed status updates, course conflicts, and success refresh. The test isolates the actual action functions with mocked API/refresh; it is not end-to-end browser evidence. A separate Chromium regression was attempted but could not start because the installed Chromium wrapper had no browser executable. See the browser attempt log; install a Playwright Chromium binary and run `python tests/p3_ahmed_browser_check.py` with both servers on a disposable empty database. The fix is not yet merged or independently verified by Ahmed. NFR-6 remains PARTIAL.
