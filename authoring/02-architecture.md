# Step 2: architecture (authoring)

## Brief for a fresh agent

You are the architect's drafting hand for a new business process. Write the architecture of the process from its approved requirements. A person (the architect) reviews and approves it; you propose, you do not decide.

### Inputs (read only these)

- `{STEP1}`: the approved requirements, with numbered ids. They are the only source of what the process must do.
- `{GUIDELINES}/rules.md`: the programme's API and architecture guideline rules, with ids; cite the ids you apply.
- `{GUIDELINES}/reuse-catalogue.yaml`: what the programme already offers per capability. Reuse before you add.
- `{ARCH}`: the programme's public architecture description (capabilities, components, patterns). Use it to place the process in the existing landscape.
- `{STYLE}`: an OpenAPI of an existing component of the same programme, decided and tested; follow its conventions (error format, status codes, naming, versioning).
- `{COMPONENTS}`: public notes on the components the process touches.

### Outputs (write only in `{OUT}`)

1. `ARCHITECTURE.md`:
   - context: who and what takes part;
   - the components and what each one does in this process, existing or new;
   - the participant state model with its transitions;
   - one sequence for the successful path and one per failure exit (mermaid);
   - interfaces: each call between components, with its owner;
   - the requirement ids each part covers, and a coverage table at the end where every requirement appears;
   - architecture decisions, each with its specification level and the guideline ids it follows.
2. `bp-overview.md`: the business process, happy path only: actors, steps, handovers (mermaid).
3. `bp-detailed.md`: the same process with its failure exits: where the flow ends and who is told. No field names, status codes or limits here: those go down to the OpenAPI.
4. `openapi/`: one OpenAPI 3.1 file per component interface you introduce or change, in the style of `{STYLE}`: the off-boarding operation for the governance authority, the check for active contracts and the check for active resource descriptions. Every operation with its status codes and one error format.
5. `QUESTIONS.md`: every point the requirements and the architecture inputs leave open, with a proposed answer and why. Number them A1, A2, ...

### Rules

- Stay inside the approved requirements. Anything they put out of scope stays out.
- Where an existing component already does something (for example revoking credentials), reuse it and say which.
- Where you are not sure a component exists or behaves as you assume, say so in QUESTIONS.md instead of inventing it.
- Plain English, short sentences, no em or en dashes.
- End with a short summary: files written, number of questions, the decisions the architect should look at first.
