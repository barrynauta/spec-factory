# Authoring steps 1 to 5

The pipeline (`pipeline/`) checks and builds from specifications that already exist. These briefs **write** the specifications of a new process, one life-cycle step at a time, in the same formats the pipeline reads, so that steps 10 to 70 can take over afterwards.

| Brief | Life-cycle step | Writes | Approved by |
|---|---|---|---|
| (none: people write it) | 1 Requirements | numbered requirements; an AI check lists open questions with proposed answers | the business owner |
| [02-architecture.md](02-architecture.md) | 2 Architecture | architecture description, business process views, OpenAPI, open questions | the architect |
| [03-user-stories.md](03-user-stories.md) | 3 User stories | stories in the pipeline's story format, without criteria | the product owner |
| [04-acceptance-criteria.md](04-acceptance-criteria.md) | 4 Acceptance criteria | main criteria (people, or AI drafted for review) and corner cases (AI), each marked | the product owner |
| [05-ux-ui.md](05-ux-ui.md) | 5 UX and UI | screens, text catalogue, navigation, patterns, wireframes | the designer |

Rules for every authoring step:
- Read only the inputs the brief names. Never correspondence, meeting notes or contract material.
- Write only in the step's own folder.
- Never decide for the approver: every open point goes into `QUESTIONS.md` with a proposed answer.
- Each decision names its specification level (see `pipeline/check_gate.py`, LEVELS): business process views stay at overview (happy path) and detailed (failure exits); detail goes down to rules, stories and the OpenAPI.
- No em or en dashes in the output.
