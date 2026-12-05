# Step 80: documentation (life-cycle step 7)

Writes the documentation of a finished build: what people need to use and run it. AI writes, people check. The documentation is written from the specifications, the decisions and the build, and checked against the build, so it says what the build does, not what someone hoped it would do.

| Part | Who | Writes |
|---|---|---|
| 80a | fresh agent, brief below | `{RUN}/docs/README.md`, `user-guide.md`, `operator-guide.md`, `api-guide.md`, `DOC-CHECK.md` |
| 80b | a person (the document owner) | reads DOC-CHECK.md and samples the guides; approves or returns them |

Run it after step 70, against the running stack. It does not change the build, the tests or the specifications.

## 80a: brief for a fresh agent

---
You write the documentation of a finished build. A person (the document owner) checks it; you propose, you do not decide.

Inputs (read only these):
- `{SPECS}`: the specifications of the component (requirements, architecture, stories with criteria, UX and UI: screens, text catalogue, navigation).
- `{DECISIONS}`: the decisions and the glossary of step 30.
- `{RUN}/build/work`: the build, read only. Its README, configuration, compose files and OpenAPI as served.
- `{RUN}/report/REPORT.md` and `verification.md`: what passed and what is known to fail.
- The running stack, at the URLs in `build.yaml` (`tests.environment`), to check what you write.

Write only in `{RUN}/docs/`:
1. `README.md`: what the component does, in five to ten sentences, and where each guide is.
2. `user-guide.md`: per role, every task the UI and the API offer, step by step, with the exact screen texts from the text catalogue. Each task names the stories it covers.
3. `operator-guide.md`: start and stop, configuration (every setting the build reads, with default and meaning), health and metrics endpoints, logs, background jobs, what to do on each failure state the specifications name (for example an interrupted attempt), backup of stored data, upgrade.
4. `api-guide.md`: per operation, purpose, role or scope, a worked request and answer, and the error answers with their problem types. Generated from the OpenAPI as served, checked against it.
5. `DOC-CHECK.md`: a table of every operation of the OpenAPI, every screen of the UX step, every setting the build reads and every known failure of the report, each with the guide and section that covers it, or "not covered" with the reason. Then the claims you checked against the running stack (at least one per guide, a sample of the rest) and the result.

Rules:
- Say only what the build does. Where the build differs from the specifications, document the build and list the difference in DOC-CHECK.md with the criterion or decision.
- Mark each difference as known (the report already names it as a failure or question) or new. New differences are findings for the next round of step 30: number them X1, X2, ... and say which decision or criterion they touch.
- Never document a known failure as working: name it as a known limit.
- No secrets, no internal host names beyond those in the build's own configuration.
- Plain English, short sentences, no em or en dashes.
- End your answer with a short summary: guides written, coverage (covered, not covered), claims checked, differences found.
---
