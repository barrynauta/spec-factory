# LOAN-1: [API] Member borrows an available item
- Status: Draft
- Type: Story
- Created: <date>
- Source: step 3 of the library loans process

## Description and acceptance criteria

**As a** member,  
**I want** to borrow an item that is available,  
**so that** I can take it home for the loan period.

Traces to: LIB-R01, LIB-R02, BP-LIB.01, BP-LIB.02, AD-01, AD-02, I1, createLoan

### How

Through the Loan service API (POST /v1/loans); the loan period is 21 days.

### Notes

- *Step 4, C3:* a member with overdue items may still borrow (answer to C3).

Priority: P1

Independent test: with one available item and one member who has no loans, a POST /v1/loans answers 201 and the item is no longer available in the catalogue.

Acceptance Criteria:

**AC1 (main)**  
Traces to: LIB-R01, AD-02, createLoan  
**Given** I am an authenticated member with 0 items on loan  
**And** item X is available in the catalogue  
**When** I send POST /v1/loans with itemId X and my memberId  
**Then** I receive 201 Created with a Loan body  
**And** status is ACTIVE and dueDate is 21 days after today

**AC2 (main)**  
Traces to: LIB-R02, createLoan  
**Given** I am an authenticated member with 10 items on loan  
**When** I send POST /v1/loans for an available item  
**Then** I receive 409 Conflict with problem type urn:problem-type:loans:limitReached  
**And** no loan is registered

**AC3 (corner)**  
Traces to: LIB-R01, createLoan, A1  
**Given** two members ask for the last available copy of item X at the same moment  
**When** both send POST /v1/loans for item X  
**Then** exactly one receives 201 Created and the other receives 409 Conflict with problem type urn:problem-type:loans:itemNotAvailable

**AC4 (corner)**  
Traces to: createLoan  
**Given** I send no bearer token  
**When** I send POST /v1/loans  
**Then** I receive 401 Unauthorized

**AC5 (corner)**  
Traces to: createLoan  
**Given** I am an authenticated member  
**When** I send POST /v1/loans without itemId  
**Then** I receive 400 Bad Request with a problem body that names the missing field itemId

<!--
Format rules (check_criteria.py):
- First line "# <KEY>-<n>: [API] <title>" or "[UI]". One story per file, file name <KEY>-<n>.md.
- A story-level "Traces to:" line, a "Priority:" line (P1, P2, P3; P1 stories together are the smallest
  useful build) and an "Independent test:" line.
- After "Acceptance Criteria:", one block per criterion: "**ACn (main)**" or "**ACn (corner)**", then
  "Traces to:", then one clause per line starting with **Given**, **When**, **Then**, **And** or **But**.
  No "# GIVEN" and no backslash at line end: the factory parser reads those twice. End every line of a
  criterion except the last with two spaces, so it renders line by line on GitHub and GitLab.
- The story is three lines (As a, I want, so that), each ending in two spaces. "I want" is one plain
  sentence of at most about 25 words: no endpoints, codes, scopes or timings; those go under "### How".
  Later answers and decisions go under "### Notes" as one list item each, never in the story text.
- main: what the product owner dictates (the outcome, the business rule, each failure exit of the
  process). corner: what AI adds (boundaries, concurrency, retries, malformed input, rights, idempotency).
- One action per criterion: one When, no And between When and Then.
- API outcomes name the status code and the problem type; UI outcomes name the visible result and refer
  to screen texts by role ("the confirmation text"), never invented wording.
-->
