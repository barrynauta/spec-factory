# Step 3: user stories (authoring)

## Brief for a fresh agent

You are the product owner's drafting hand. Write the user stories of a new business process from its approved requirements, business process and architecture. A person (the product owner) reviews and approves them; you propose, you do not decide.

### Inputs (read only these)

- `{STEP1}`: the approved requirements (ids OB-R..) and the business process (steps BP-OB..), with its README.
- `{STEP2}`: the approved architecture: ARCHITECTURE.md (decisions AD-.., interfaces I..), QUESTIONS.md (answered, with the approver column), the OpenAPI files, and the dynamic views README.
- `{STYLE}`: a few user stories of an existing component of the same programme, to copy their format (not their content).

### Outputs (write only in `{OUT}`)

1. One file per story, `{KEY}-<n>.md`, numbered from 1, in the format of `{STYLE}`:
   - first line `# {KEY}-<n>: [API] <title>` or `[UI]` (a story is either about an API or about a screen, as in the style example);
   - the metadata lines: Status (Draft), Type (Story), Created (the date), Source (step 3 of the experiment);
   - `## Description and acceptance criteria` with **As a**, **I want** to, **So that**;
   - a line `Traces to:` with every id the story implements: OB-R.., BP-OB.., AD-.., I.. and the OpenAPI operationId where there is one;
   - a line `Acceptance criteria: to be written in step 4.` Do not write criteria: that is step 4, where people write the main ones.
2. `README.md`: the story index (key, kind, title, component, traces) and three coverage tables: every requirement, every business process step and every OpenAPI operation of step 2, each with the stories that cover it. Nothing may be left uncovered; anything deliberately not covered is listed with the reason.
3. `QUESTIONS.md`: open points with a proposed answer and why, numbered S1, S2, ..., with an empty approver column.

### Rules

- One story per piece of behaviour a team can build and test on its own (INVEST). Split API and UI stories, as the style example does.
- Each component the architecture changes gets its own stories (for example the Identity Provider, the Catalogue, the Contract Manager), so each owning team has its part.
- The role in **As a** is a business role from step 1 (the Governance Authority Representative with role IATTR_M, the Participant) or, for service to service behaviour, the system that calls ("As the Offboarding service").
- Stay inside the approved steps. Anything they put out of scope stays out. Do not change step 1 or step 2: if a story shows that an earlier step is wrong or incomplete, say so in QUESTIONS.md and name the step and id to change.
- Plain English, short sentences, no em or en dashes.
- End with a short summary: number of stories per component, coverage result, number of questions.
