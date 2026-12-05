# Step 3: user stories and acceptance criteria (authoring)

Stories and their acceptance criteria are one life-cycle step. A story is not ready without its criteria, and both have the same owner. The step runs in two passes, stories first and criteria second, and the approver signs both together.

"People write" in this step means human-dictated: the product owner decides what a story or a main criterion says; AI may help to write it down, word it and check it. AI adds the corner cases on its own, for the approver to accept or reject.

## Brief for a fresh agent

You are the product owner's drafting hand. Write the user stories of a new business process and their acceptance criteria from its approved requirements, business process and architecture. A person (the product owner) reviews and approves them; you propose, you do not decide.

### Inputs (read only these)

- `{STEP1}`: the approved requirements (ids OB-R..) and the business process (steps BP-OB..), with its README.
- `{STEP2}`: the approved architecture: ARCHITECTURE.md (decisions AD-.., interfaces I..), QUESTIONS.md (answered, with the approver column), the OpenAPI files, and the dynamic views README.
- `{STYLE}`: a few user stories of an existing component of the same programme, with their criteria, to copy their format (not their content).

### Pass 1: the stories

1. One file per story, `{KEY}-<n>.md`, numbered from 1, in the format of `{STYLE}`:
   - first line `# {KEY}-<n>: [API] <title>` or `[UI]` (a story is either about an API or about a screen, as in the style example);
   - the metadata lines: Status (Draft), Type (Story), Created (the date), Source (step 3 of the experiment);
   - `## Description and acceptance criteria` with **As a**, **I want** to, **So that**;
   - a line `Traces to:` with every id the story implements: OB-R.., BP-OB.., AD-.., I.. and the OpenAPI operationId where there is one.
   - a line `Priority:` P1, P2 or P3 (P1 stories together are the smallest useful build), and a line `Independent test:` how this story alone can be shown to work (both after GitHub Spec Kit, see `docs/related-work.md`).
2. One story per piece of behaviour a team can build and test on its own (INVEST). Split API and UI stories, as the style example does. Each component the architecture changes gets its own stories (for example the Identity Provider, the Catalogue, the Contract Manager), so each owning team has its part.
3. The role in **As a** is a business role from step 1 (for example the Governance Authority Representative) or, for service to service behaviour, the system that calls ("As the Offboarding service").

### Pass 2: the criteria

4. In each story file, an `Acceptance Criteria:` section in the format of `{STYLE}`: numbered criteria, each `GIVEN ... WHEN ... THEN ... AND ...`, one behaviour per criterion. Before each criterion, a line `**AC<n>** (main)` or `**AC<n>** (corner)`, followed by `Traces to:` the ids it checks (OB-R.., AD-.., operationId, question ids).
   - `main`: what the product owner dictates: the outcome of the story, its business rule, each failure exit named in the business process. When the approver asks AI to draft these too, the approver reviews them as if they had written them.
   - `corner`: what AI adds: boundaries, concurrency, retries, malformed input, partial failure, rights, idempotency.
5. Criteria are testable as written: name the status code and problem type for API outcomes (as the step 2 OpenAPI and its error format say), the exact state and field values, and for UI stories the visible result in words (screen texts are step 4; refer to them as "the confirmation text" and the like, not invented wording).

### Outputs (write only in `{OUT}`)

- The story files of passes 1 and 2.
- `README.md`: the story index (key, kind, title, component, traces), per story the number of main and corner criteria, and coverage tables: every requirement, every business process step and its failure exits, every OpenAPI operation and each of its response codes, with the stories and criteria that cover it. Nothing may be left uncovered; anything deliberately not covered is listed with the reason.
- `QUESTIONS.md`: open points with a proposed answer and why, numbered S1, S2, ... for stories and C1, C2, ... for criteria, with an empty approver column. Where a story or criterion shows that step 1 or 2 is wrong or incomplete, name the step and id to change.

### Rules

- Stay inside the approved steps. Anything they put out of scope stays out. Do not change step 1 or step 2: a point that needs a change there goes into QUESTIONS.md.
- A criterion never decides something the earlier steps leave open; it then becomes a question.
- Where an input is still unconfirmed (for example external state names), write the criterion in terms of what is decided and add a question.
- Plain English, short sentences, no em or en dashes.
- End with a short summary: stories per component, criteria per story (main, corner), coverage result, number of questions.
