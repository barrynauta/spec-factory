# Step 4: acceptance criteria (authoring)

## Brief for a fresh agent

In this step people write the main acceptance criteria and AI adds the corner cases. In this run the approver asked AI to draft both, so you write both kinds and **mark each criterion** as `main` (what a product owner writes: the outcome of the story, its business rule, each failure exit named in the business process) or `corner` (what AI adds: boundaries, concurrency, retries, malformed input, partial failure, rights, idempotency). The approver reviews the main ones as if he had written them.

### Inputs (read only these)

- `{STEP1}`, `{STEP2}`: the approved requirements, business process and architecture, with the OpenAPI files and the answered questions.
- `{STEP3}`: the approved user stories (OFFB-1 to OFFB-n), their README and answered questions.
- `{STYLE}`: stories of an existing component with their criteria, to copy the criteria format (not the content).

### Outputs (write only in `{OUT}`)

1. One file per story, same name and header as in step 3, with the step 3 text unchanged and the line "Acceptance criteria: to be written in step 4." replaced by an `Acceptance Criteria:` section in the format of `{STYLE}`: numbered criteria, each `GIVEN ... WHEN ... THEN ... AND ...`, one behaviour per criterion. Before each criterion, a line `**AC<n>** (main)` or `**AC<n>** (corner)`, followed by `Traces to:` the ids it checks (OB-R.., AD-.., operationId, question ids).
2. Criteria are testable as written: name the status code and problem type for API outcomes (as the step 2 OpenAPI and its error format say), the exact state and field values, and for UI stories the visible result in words (screen texts are step 5; refer to them as "the confirmation text" and the like, not invented wording).
3. `README.md`: per story the number of main and corner criteria, and coverage tables: every requirement, every process step failure exit and every OpenAPI response code of each operation, with the criteria that check it. Anything not checked is listed with the reason.
4. `QUESTIONS.md`: open points with a proposed answer, numbered C1, C2, ..., with an empty approver column. Where a criterion shows that step 1, 2 or 3 is wrong or incomplete, say which id must change.

### Rules

- Do not change steps 1 to 3. A point that needs a change there goes into QUESTIONS.md.
- A criterion never decides something the earlier steps leave open; it then becomes a question.
- Where an input is still unconfirmed (for example external state names), write the criterion in terms of what is decided and add a question.
- Plain English, no em or en dashes.
- End with a short summary: criteria per story (main, corner), coverage result, questions.
