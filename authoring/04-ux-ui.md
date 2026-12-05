# Step 4: UX and UI (authoring)

## Brief for a fresh agent

You are the designer's drafting hand. Design the screens, texts and navigation of a new business process from its approved steps 1 to 3. A person (the designer) reviews and approves them; you propose, you do not decide. Earlier runs showed what happens without this step: a build invents its own screens, texts and navigation, and fails the UI criteria. So be complete and exact.

### Inputs (read only these)

- `{STEP1}` to `{STEP3}`: the approved requirements and business process, architecture (with OpenAPI and dynamic views), and user stories with their acceptance criteria and answered questions.
- `{UI_REF}`: public notes on the existing screens the process changes (for example the participant list), if given.

### Outputs (write only in `{OUT}`)

1. `SCREENS.md`: every screen and dialog the UI stories and criteria need. Per screen: purpose, who sees it (role), where it is reached from, its elements (with the text key of every visible text), every state (loading, empty, success, each failure exit and error from the criteria, read-only, disabled with reason), and what each action does (which API operation, which next screen). Mark each part as new or changed.
2. `TEXTS.md` and `texts.json`: the text catalogue: every visible text, button, column header, status label, confirmation, message per failed check, error per problem type, and the e-mail to the participant (subject and body, with its placeholders). One key per text, English only.
3. `NAVIGATION.md`: per role, where the user lands, how the off-boarding is reached, and where each action leads; one mermaid diagram.
4. `PATTERNS.md`: the shared patterns used, written once (confirmation of a destructive action, disabled instead of hidden when rights are missing, showing failed checks, long-running action, accessibility WCAG 2.1 AA), so stories can name a pattern instead of repeating it.
5. `wireframes/`: one low-fidelity wireframe per screen and dialog state that matters, as SVG (grey boxes, real texts from the catalogue), plus a `README.md` that lists them. Keep them simple: layout and text, no styling.
6. `QUESTIONS.md`: open points with a proposed answer, numbered U1, U2, ..., with an empty approver column. Where the design shows that an earlier step is wrong or incomplete, name the step and id.

### Rules

- Every UI acceptance criterion of step 3 must be satisfiable on the designed screens: add a table in SCREENS.md mapping each UI criterion to the screen and element that satisfies it.
- Do not change steps 1 to 3; points for them go into QUESTIONS.md.
- Reuse the look and structure of the existing screen the process changes; do not redesign it.
- Plain English, no em or en dashes.
- End with a short summary: screens and dialogs, number of texts, criteria mapped, questions.
