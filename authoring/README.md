# Authoring steps 1 to 4

The pipeline (`pipeline/`) checks and builds from specifications that already exist. These briefs **write** the specifications of a new process, one life-cycle step at a time, in the same formats the pipeline reads, so that steps 10 to 70 can take over afterwards.

| Brief | Life-cycle step | Writes | Approved by |
|---|---|---|---|
| (none: people write it) | 1 Requirements | numbered requirements; an AI check lists open questions with proposed answers | the business owner |
| [02-architecture.md](02-architecture.md) | 2 Architecture | architecture description, business process views, OpenAPI, open questions | the architect |
| [03-stories-and-criteria.md](03-stories-and-criteria.md) | 3 User stories and acceptance criteria | stories in the pipeline's story format, each with its criteria: main (dictated by people) and corner cases (AI), each marked | the product owner |
| [04-ux-ui.md](04-ux-ui.md) | 4 UX and UI | screens, text catalogue, navigation, patterns, wireframes | the designer |

"People write" always means human-dictated: a person decides what the text says, and AI may help to write it down, word it and check it. User stories and acceptance criteria are one step (since 5 Dec 2026): a story is not ready without its criteria, and both have the same owner.

**Changes to existing components.** When a new process changes a component that already has specifications, write the change as a delta, not as a new full specification: per component, the requirements, operations and criteria that are added, modified (with the old text) or removed. When the change is approved and built, the delta is merged into that component's specifications. The pattern follows OpenSpec (`docs/related-work.md`); the Off-boarding experiment did this by hand with its `*-offboarding-changes.yaml` files.

Rules for every authoring step:
- Read only the inputs the brief names. Never correspondence, meeting notes or contract material.
- Write only in the step's own folder.
- Never decide for the approver: every open point goes into `QUESTIONS.md` with a proposed answer.
- Each decision names its specification level (see `pipeline/check_gate.py`, LEVELS): business process views stay at overview (happy path) and detailed (failure exits); detail goes down to rules, stories and the OpenAPI.
- No em or en dashes in the output.
