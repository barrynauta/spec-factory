# Change <change-id>: <title> (delta spec)

For a change to a component that already has approved specifications: write what is added, modified or removed, not a new full specification. When the change is approved and built, the carrier merges the delta into the component's specifications and the journal records it. After OpenSpec (see `docs/related-work.md` in the engine).

Component: Loan service. Specifications changed: steps 1 to 3 of library loans, approved <date>.
Why: (one paragraph, with the decision or requirement that asks for it)
Approver per step: business owner (1), architect (2), product owner (3).

## ADDED

| Id | Step | Text |
|---|---|---|
| LIB-R14 | 1 | A member can pause all reminders for up to 30 days. |
| pauseReminders | 2 | POST /v1/members/{memberId}/reminder-pause, 201, 400, 401, 409 |
| LOAN-12 | 3 | [API] Member pauses reminders, with criteria AC1 to AC4 |

## MODIFIED

| Id | Step | Old text | New text |
|---|---|---|---|
| LIB-R04 | 1 | The member gets a reminder 3 days before the due date and on the first day after it. | The member gets a reminder 3 days before the due date and on the first day after it, unless reminders are paused (LIB-R14). |

## REMOVED

| Id | Step | Text | Why |
|---|---|---|---|

## Checks

The check scripts run on the specifications with the delta merged in a scratch copy, before approval: `check_ids.py`, `check_criteria.py`, `check_files.py`.
