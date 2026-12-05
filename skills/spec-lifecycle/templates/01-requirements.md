# Library loans: requirements (step 1)

Status: draft. Approver: business owner. "People write" means human-dictated: the business owner decides what each requirement says; AI may help to write it down, word it and check it. Nothing here is invented by AI.

## 1. Purpose

Two or three sentences: what the process is for and who gains from it.

Members borrow items from the library and return them. The library wants loans to be fair (reserved items go to the member who waits) and late returns to be followed up without staff work.

## 2. Scope

| In scope | Out of scope |
|---|---|
| Borrowing, renewing and returning an item | Buying items for the collection |
| Reservations of items on loan | Fines and payments |
| A reminder before and after the due date | Inter-library loans |

## 3. Actors

| Actor | Who | Note |
|---|---|---|
| Member | A registered library member | Borrows, renews, reserves |
| Librarian | Library staff | Registers loans and returns at the desk |
| Loan service | The system | Sends reminders |

## 4. Requirements

One row per requirement. Source: where it comes from (law, policy, guideline id, the business owner's dictation with date). Rationale: why it holds. A requirement says what, never how.

| Id | Requirement | Source | Rationale |
|---|---|---|---|
| LIB-R01 | A member can borrow an item that is available, for a fixed loan period. | business owner, dictated <date> | The core of the service. |
| LIB-R02 | A member can have at most 10 items on loan at the same time. | library policy, section 3 | Keeps items available for others. |
| LIB-R03 | A member can renew a loan once, unless another member has reserved the item. | business owner, dictated <date> | Fairness to waiting members. |
| LIB-R04 | The member gets a reminder 3 days before the due date and on the first day after it. | business owner, dictated <date> | Fewer late returns without staff work. |
| LIB-R05 | Personal data of a member is kept no longer than 12 months after the last loan. | data protection law, art. 5(1)(e) | Storage limitation. |

## 5. Process steps

The steps in business terms, happy path first, then each failure exit in words. Step 2 draws them as views; the ids stay stable.

| Id | Step | Actor | Requirements | Failure exits |
|---|---|---|---|---|
| BP-LIB.01 | Member asks to borrow an item | Member | LIB-R01 | item not available; limit of LIB-R02 reached |
| BP-LIB.02 | Librarian registers the loan | Librarian | LIB-R01, LIB-R02 | none |
| BP-LIB.03 | Loan service sends reminders | Loan service | LIB-R04 | e-mail cannot be delivered: the librarian is told |
| BP-LIB.04 | Member renews or returns the item | Member, Librarian | LIB-R03 | renewal refused: item reserved or already renewed |

## 6. Quality targets

Only targets the business owner states. Measurable, or marked "to measure in step 2".

| Id | Target | Source |
|---|---|---|
| LIB-R06 | A loan is registered within 2 seconds for 95% of requests at 50 requests per second. | business owner, dictated <date> |

## 7. Known limits

What the business owner accepts as not covered, with the reason.

- A member who never gives an e-mail address gets no reminders (LIB-R04).

## 8. Open questions

In [QUESTIONS.md](QUESTIONS.md), ids Q1, Q2, ... Each with a proposed answer from the AI check; the business owner decides.
