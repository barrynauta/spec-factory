# ADR-<nnn>: <short title of the decision>

Adapted from the Simpl-Open architecture decision template (code.europa.eu/simpl/simpl-open/foundations/architecture, `adr/template.md`, EUPL 1.2), which is loosely based on [MADR](https://adr.github.io/madr/). Use it for every change to the approved baseline (`STANDARDS.md`): adopting, changing, deviating from or retiring a standard, method, pattern, guideline or tool, and for architecture decisions that reach beyond one process.

## 1. Context and scope

### 1.1 Metadata

| Field | Value |
|---|---|
| Id | ADR-<nnn> |
| Title | |
| Author(s) | role(s) |
| Date | YYYY-MM-DD |
| Status | Draft / Proposed / Approved / Rejected / Superseded by ADR-<nnn> |
| Baseline entries affected | STD-.. (adopt, change, deviate, retire) |
| Scope | programme-wide / one process: <name> |
| Related process steps and requirements | BP-.., <prefix>-R.. |
| Related non-functional requirements | |

### 1.2 Problem statement and context

The problem or opportunity, why it matters, and the known constraints (architectural, regulatory, organisational). Do not name a solution here.

### 1.3 Scope and non-scope

What this decision covers and what it explicitly excludes.

## 2. Capability context (complete before any option)

| Capability | Description | Related process steps | Importance (critical, high, medium, low) | Domains affected (business, data, application, technology, security, operations) |
|---|---|---|---|---|
| | | | | |

Capabilities are solution-agnostic.

## 3. Decision drivers

Which drivers matter for this decision, and how much. Narrative reasons are required; weights are optional.

| Driver | What is assessed | Evidence to give |
|---|---|---|
| Functional coverage | Coverage per capability, gaps, extension without redesign | coverage per capability: covered, partly, not |
| Architectural fit | Fit with the reference architecture, existing components, needed exceptions | fit statement, adaptations, impact on existing building blocks |
| Data model fit | Fit with the conceptual data model and the data modelling guidelines (STD-02) | entities affected, new or changed CDM entries |
| Interoperability | Technical, semantic, organisational, legal | standards and protocols, constraints |
| Regulatory alignment | Applicable regulations (for example data protection, data, AI and identity legislation) | compliance mapping, gaps |
| Sovereignty and openness | Licence compatibility, lock-in, sustainability of the project | licence analysis, dependencies, governance of the project |
| Maturity | Technology readiness, production use, support | readiness level, adopters, history |
| Maintainability | Modularity, testability, learning curve | |
| Performance and scale | Resource use, scaling model, behaviour under load | benchmarks or projections, capacity assumptions |
| Cost | Three to five year total cost: licences, infrastructure, training, integration, exit | cost breakdown and assumptions |
| Security | Fit with the security model, vulnerability management | |
| Risk | Technical, operational, legal, vendor | |
| Integration complexity | Effort, dependencies, deployment, change impact | integration sketch, adapters needed |

### 3.1 Governance check

Who can decide this: the step's approver, the architecture board, or escalation to the programme's technical governance; and why.

## 4. Considered options

At least two options where feasible, including "keep the current baseline entry". Per option: id, name, type (standard, method, pattern, tool, framework), purpose, capabilities supported, and the evidence per driver.

## 5. Comparison (optional)

Scale, weights and a short narrative per option.

## 6. Outcome

### 6.1 Decision

The option chosen, and whether it reuses, extends or combines.

### 6.2 Justification

Why chosen, trade-offs accepted, why the alternatives were rejected.

### 6.3 Consequences

Constraints it adds, lock-in or flexibility, impact on later choices, migration or replacement.

### 6.4 Change to the baseline

| STANDARDS.md entry | Before | After |
|---|---|---|
| STD-.. | | |

Which steps and specifications must be updated (carried as a decision of `DECISIONS.md`), and from which version on.

## 7. Related initiatives

Name, type, role in the decision, reuse mode, dependencies.

## 8. Approval

| Role | Decision | Date |
|---|---|---|
| owner of the baseline entry | | |
| architect | | |

Only the people named here approve. AI may draft every section; it never fills this table.
