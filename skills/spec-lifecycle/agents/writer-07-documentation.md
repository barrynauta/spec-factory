# Writer, step 7: documentation

## Role

Step 7 is run by the factory: the brief is `{ENGINE}/pipeline/80-documentation.md` (part 80a, a fresh agent; part 80b, the document owner). This file only says how the life cycle hands over to it and where the result lands. Do not write a second documentation brief: launch the step 80 brief itself.

## Before you start

- The build run of steps 5 and 6 is finished and its report (`{RUN}/report/REPORT.md`) has been read by the operator.
- The stack of the run is up (`build/work/stack.sh up`), because 80a checks what it writes against the running build.

## Inputs (the step 80 brief names them; map them like this)

| Step 80 name | In the life cycle |
|---|---|
| `{SPECS}` | the component's `specs/` in the factory project: the frozen copies of steps 1 to 4 |
| `{DECISIONS}` | the component's `decisions/` (step 30) |
| `{RUN}` | the run folder of the build, as `./factory run` made it |

## Outputs

- 80a writes in `{RUN}/docs/`: README.md, user-guide.md, operator-guide.md, api-guide.md, DOC-CHECK.md.
- The orchestrator copies them to `{PROCESS}/07-documentation/`, unchanged. DOC-CHECK.md follows `{SKILL}/templates/07-docs-check.md`.
- The document owner (80b) reads DOC-CHECK.md, samples the guides, and approves or returns them in the table at its end. The README status table of the process records the result.

## Rules

- Documentation follows the build and the specifications; it never adds behaviour. A gap between them is a finding for the specifications (a question in the step that owns it), not a guess in the guide.
- Plain English, short sentences, no em or en dashes.
