# Library loans: journal

Started <date>. Operator: <role>. Approvers: business owner (step 1), architect (step 2), product owner (step 3), designer (step 4), operator at the factory gates (steps 5 and 6), document owner (step 7).

One entry per event, newest last. An entry says what happened, which ids changed, and the counts after it (from `scripts/counts.py`). Entries are never rewritten; a correction is a new entry.

## Step 1 drafted (<date>)

- The business owner dictated 12 requirements (LIB-R01 to LIB-R12) and 6 process steps (BP-LIB.01 to BP-LIB.06).
- AI check: 4 open questions (Q1 to Q4) with proposed answers.
- Checks: check_ids 0 errors, check_files 0 errors.

## Step 1 validated, round 1 (<date>)

- Lenses: requirements, consistency (2). Findings: 9; kept by the verifier: 6 (1 major, 5 minor); 3 refuted.
- Six questions added to 01-requirements/QUESTIONS.md (V1 to V6).

## Decisions carried (<date>)

- The business owner answered Q1 to Q4 and V1 to V6 (Approver column).
- Carried: LIB-R04 reworded (V2), LIB-R13 added (V5). Steps touched: 1. Later steps not started, nothing else to carry.
- Counts after carrying: 13 requirements, 6 process steps, 0 open questions.
