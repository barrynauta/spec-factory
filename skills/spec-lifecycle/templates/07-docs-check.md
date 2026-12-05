# Library loans: documentation check (step 7)

Written by the step 80 agent of the factory (`pipeline/80-documentation.md`), checked by the document owner. One row per claim in the guides that can be checked against the build. The document owner samples the rows and the guides, then approves or returns them.

Build: run <run id>, report `<factory project>/components/<component>/runs/<run>/report/REPORT.md`.

| # | Guide and section | Claim | Checked how | Result | Source |
|---|---|---|---|---|---|
| 1 | user-guide.md, Renew a loan | The renew button is disabled with a reason when the item is reserved | browser, SC1 with a reserved item | holds | LOAN-7/AC2, `loans.renew.reserved` |
| 2 | api-guide.md, Errors | Every error answer is application/problem+json | curl on POST /v1/loans without itemId | holds | AD-03, LOAN-1/AC5 |
| 3 | operator-guide.md, Start | The stack starts with one command | `stack.sh up` on a clean machine | holds | build README |

## Not documented, on purpose

| What | Why |
|---|---|
| Internal class structure | The code is disposable; the guides describe the boundaries only |

## Known failures carried from the run report

Every test that failed in step 70 and is named in the guides as a known limit, with its criterion id.

## Document owner

| Decision | Date | Note |
|---|---|---|
| | | approved, or returned with the rows to fix |
