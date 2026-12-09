# P3 high-level design verification

Matthew Oksanen, CS 3354 TaskTrack

## Final report section

In P2, Matthew documented TaskTrack’s high-level design and contributed the class and ER diagrams. The P3 review follows those relationships and rules into the working app. [High-level design](../high-level-design.md) · [P2 design PR #6](https://github.com/ahneematallah-boop/TaskTrack-CS3354/pull/6) · [Diagram commit](https://github.com/ahneematallah-boop/TaskTrack-CS3354/commit/e3aa41bfeb2552fcb1bef246e7b766f74af5e766)

| P2 design | P3 implementation |
| --- | --- |
| A user can own multiple courses, and a course can contain multiple assignments. | SQLite requires `courses.user_id` and `assignments.course_id` to reference existing rows. New courses use the seeded local student. The release is single-user and defers registration, login, and account isolation. |
| Renaming a course preserves its assignments. Deleting a course with assignments is blocked (UC-02). | Assignments reference the course ID, which stays the same on rename. The API returns HTTP 409 for a confirmed deletion attempt while assignments are linked. SQLite also restricts that deletion. |
| Completion is stored and overdue is calculated (UC-07, UC-08). | SQLite stores Pending or Completed. The backend marks an assignment overdue only when it is Pending and its deadline has passed. Dashboard pending includes overdue. A missing due time resolves to 11:59 p.m. in the configured time zone, which defaults to America/Chicago. |

[SQLite schema](../../data/schema.sql) · [Backend logic](../../backend/service.py) · [App configuration](../../backend/app.py)

## Verification evidence

All 10 backend tests passed on [f0205b3](https://github.com/ahneematallah-boop/TaskTrack-CS3354/commit/f0205b3ba83c6b4a3d23d7bf098b9822dedf67bf).

| Check | Expected result | Observed result |
| --- | --- | --- |
| Course rename and deletion | The assignment keeps its ID and course link after rename. Confirmed course deletion returns 409 while the assignment exists. | Pass in `test_course_rename_and_restrict_delete`. The renamed course appeared on the assignment, the API returned 409, and the assignment remained. |
| Completion and reopen | Completing an overdue assignment clears the overdue count for that item. Reopening puts it back in the Overdue filter. | Pass in `test_counts_reopen_and_filters`. The overdue count dropped from 1 to 0 on completion, and reopening returned the assignment to the Overdue filter. |
| Deadline boundary | An assignment due exactly at the current time is on time. It becomes overdue once the clock moves past its deadline. | Pass in `test_deadline_boundary_dst_and_title_tie_break`. The test used a fixed clock and advanced it by one microsecond. |

Install the [backend requirements](../../backend/requirements.txt), then run the [backend suite](../../tests/test_backend.py) from the repository root.

```sh
python -m unittest discover -s tests -v
```

The [browser regression](../../tests/p3_ahmed_browser_check.py) also passed in headless Chromium 158.0.8127.0 with a temporary SQLite database and both local servers running. It created a course and assignment, confirmed the course deletion, checked that the conflict banner stayed visible, and found the assignment still listed. To repeat, install Playwright and Chromium, start both servers using the [frontend setup guide](../../frontend/README.md) with a disposable database, then run `python tests/p3_ahmed_browser_check.py`.

## Individual demo segment

Use the [ER diagram](../diagrams/er-diagram.png) and a disposable course with one assignment. Follow the [local setup instructions](../../frontend/README.md) to run the app. In Courses, confirm deletion and show the conflict message. Switch to Assignments and show that the saved item is still there.

> Hi, I’m Matthew Oksanen from Team [team number]. In P2 I worked on TaskTrack’s high-level design and contributed the class and database diagrams. For P3 I’m showing how those relationships work in the app.
>
> One course can have multiple assignments, and each assignment points to its course. Here I’ve put an assignment under CS 3354. If I try to delete the course, TaskTrack blocks the request because there’s still an assignment attached. When I switch back to Assignments, that item is still there.
>
> The model also explains the dashboard. We save assignments as Pending or Completed. The app uses the deadline to tell whether pending work is overdue. If I complete overdue work and then reopen it, it can count as overdue again. I’ll hand it over to [next speaker].

## AI-use log

Dec. 8–9, 2026. ChatGPT/Codex compared the P2 design to the implementation, ran the automated verification, and drafted the report text and demo script. Matthew’s own walkthrough and recording are pending.
