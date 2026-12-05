# Library loans: screens (step 4)

Status: draft. Approver: designer. Drafted from the approved steps 1 to 3. Every visible text has a key in [texts.json](texts.json); the full catalogue is in TEXTS.md. Navigation is in NAVIGATION.md, shared patterns in PATTERNS.md, wireframes in wireframes/.

Traces to: LOAN-6, LOAN-7, BP-LIB.01, BP-LIB.04

## SC1 My loans (new)

- Purpose: the member sees their loans and renews one.
- Who sees it: Member.
- Reached from: the main menu, item "My loans" (`nav.myLoans`).
- Stories: LOAN-6, LOAN-7.

### Elements

| Element | Text key | Notes |
|---|---|---|
| Title | `loans.list.title` | |
| Column: item | `loans.list.column.item` | |
| Column: due date | `loans.list.column.dueDate` | date in the member's locale |
| Column: status | `loans.list.column.status` | values `loans.status.active`, `loans.status.renewed` |
| Button: renew | `loans.action.renew` | per row; disabled with reason when renewal is not allowed (pattern P2) |

### States

| State | What the member sees | Text keys |
|---|---|---|
| Loading | a progress indicator, no table | `common.loading` |
| Empty | a short sentence and a link to the catalogue | `loans.list.empty` |
| Success | the table | |
| Renew refused: item reserved | the button disabled, the reason as its tooltip | `loans.renew.reserved` |
| Error: service unavailable | an error banner with a retry button | `common.error.unavailable`, `common.action.retry` |

### Actions

| Action | Operation | Next |
|---|---|---|
| Renew | renewLoan (I1) | stays on SC1, the row shows the new due date and `loans.renew.done` |

## Criteria mapped to screens

Every UI criterion of step 3, with the screen and element that satisfies it. None may be missing.

| Criterion | Screen | Element or state |
|---|---|---|
| LOAN-6/AC1 | SC1 | Success state, table |
| LOAN-7/AC2 | SC1 | Renew refused: item reserved |
