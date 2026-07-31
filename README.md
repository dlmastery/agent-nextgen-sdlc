# Agent-NextGen SDLC

> A public research repository on software delivery when AI agents lead evidence mining and technical execution while humans retain legitimate normative authority, consequential-action boundaries, and responsibility for residual risk.

**Repository status:** Research in progress  
**Publication status:** Working papers, not peer reviewed  
**Intended audience:** Researchers, technical leaders, safety and security practitioners, and teams studying agent-led software delivery

## Purpose

This repository examines a future software development lifecycle in which capable AI agents are the primary technical actors.

The central question is no longer how agents can assist developers. It is how software organizations should operate when agents can lead technical architecture, implementation, verification, deployment, security work, and production operations across long-running, nested workflows.

Humans remain indispensable, but they are not the default research, specification, review, or coordination engine. Authorized agents should first mine and synthesize available evidence. Humans and human institutions contribute or decide where authority or inaccessible context makes that necessary:

- establishment and revision of normative product intent, prohibitions, and risk tolerance;
- correction or adjudication of provisional taste and preference models;
- private organizational and user context that agents cannot lawfully or technically access;
- normative authority over acceptable outcomes;
- approval for consequential or irreversible actions;
- ownership of residual risk.

The repository develops this thesis through research papers, conceptual models, critiques, and testable propositions. It is intended to make strong claims inspectable, not to present speculation as settled fact.

## Thesis

> `FRONTIER PROPOSITION` For specified task classes and risk tiers, a joint system in which agents lead bounded technical execution may improve selected delivery outcomes relative to defined alternatives, provided meaningful human authority, independent evidence, containment, recovery, governance, and protected-outcome constraints are demonstrated under a preregistered evaluation. Existing coding benchmarks and bounded human–AI studies do not establish reliable enterprise autonomy, universal superiority, or inevitable adoption.

In this model:

1. Humans establish or authorize normative intent, prohibitions, rights trade-offs, and risk tolerance; agents may identify contradictions and propose revisions but cannot silently change them.
2. Agent teams autonomously mine authorized research, preferences, user/context evidence, requirements, code, risk, evaluation signals, telemetry, failures, feedback, and process friction before translating bounded findings into architectures, plans, software, tests, deployments, security controls, and operational responses.
3. Agents may evaluate and revise one another through nested execution and assurance loops; same-family or shared-context review remains dependent checking unless independence is engineered and measured.
4. Humans intervene by exception where private context, contested values or preferences, low-confidence conflict, high consequence, weak reversibility, control failure, or unacceptable residual risk requires an authorized decision.
5. Runtime evidence feeds back into the system’s understanding of intent and into subsequent technical decisions.

This is not a proposal to remove humans from software delivery. It is a proposal to stop treating the human-authored specification as the permanent center of the process.

> `INFORMED HYPOTHESIS` For uncertain, reversible, and observable work, a static specification may become an inadequate primary controller when agent teams can discover constraints, test alternatives, and respond to runtime conditions faster than a document can be responsibly revised. The replacement is not “no specification.” It is a proposed continuous relationship among four changing objects:

- **Autonomous mining fabric:** authorized, provenance-preserving collection and analysis of research, preference, context, code, risk, evaluation, telemetry, failure, feedback, and process evidence.
- **Living intent:** the current goals, constraints, priorities, prohibitions, and unresolved product judgments.
- **Living blueprint:** the agents’ inspectable technical model of the system, including architecture, assumptions, interfaces, controls, tests, and deployment strategy.
- **Runtime assurance:** evidence from execution, evaluation, observability, security analysis, incidents, and production behavior.

These objects must remain traceable to one another. A system should be able to explain which source produced a finding, which authority permitted its use, which intent authorized a technical decision, which blueprint encoded it, and which runtime evidence supports or challenges it. The detailed taxonomy and control contract are in the [Autonomous Mining Control Plane](./research/autonomous-mining-control-plane.md).

## Scope

This repository studies:

- agent-led technical architecture and implementation;
- autonomous taste, research, user/context, requirement, codebase, risk, evaluation, telemetry, failure, feedback, and process mining;
- multi-agent planning, delegation, review, and escalation;
- autonomous testing, deployment, security, and operations;
- human authority in systems where humans are no longer the main executors;
- nested high-autonomy teaming loops;
- continuous intent capture and revision;
- calibrated abstention and sparse human exception handling;
- executable and inspectable technical blueprints;
- runtime assurance and evidence-backed release decisions;
- trust calibration, failure containment, reversibility, and accountability;
- the limits of specification-driven development for frontier agent teams;
- organizational and governance changes required by agent-led delivery.

The repository avoids scalar **L5/L6** shorthand. High-autonomy arrangements are instead described by observable authority, persistence, supervision, escalation, containment, recovery, release, and residual-risk-acceptance properties.

### Out of scope

This repository is not:

- a claim that present-day agents already satisfy every capability discussed here;
- a production readiness certification for any agent framework;
- a complete safety or governance standard;
- a substitute for legal, security, compliance, or domain review;
- an argument that all human participation is waste;
- a defense of unsupervised action in high-consequence environments;
- a forecast with a guaranteed timeline.

Examples may describe systems beyond current reliable capability. Those passages must be labeled as hypotheses or frontier propositions rather than evidence.

## Paper index

| Paper | Central question | Status |
|---|---|---|
| **[Agent-First, Human-Second](./papers/agent-first-human-second.md)** | What operating model follows when agents lead technical execution while humans retain product, normative, and risk authority? | `WORKING DRAFT` |
| **[Beyond the Specification: An Academic Critique of Specification-Driven Development for Frontier Agent Teams](./papers/beyond-the-specification.md)** | When does a comprehensive human-authored ex ante specification become a costly or ineffective primary control for adaptive agent teams, and where does rigorous specification remain superior? | `WORKING DRAFT` |

Both paths now contain working drafts. They are not peer reviewed and do not claim demonstrated superiority for agent-first delivery.

### Paper I: Agent-First, Human-Second

This paper develops the repository’s constructive thesis. It will examine:

- the division of labor between agent execution and human authority;
- nested high-autonomy teaming loops with explicit authority and recovery boundaries;
- technical delegation, peer review, adversarial checking, and escalation;
- living intent, living blueprints, and runtime assurance;
- an autonomous evidence-mining fabric with provenance, privacy, confidence, contradiction, and expiry controls;
- how responsibility changes when implementation is no longer primarily human work;
- conditions under which human intervention adds value or creates delay without improving outcomes;
- mechanisms for traceability, reversibility, containment, and accountable release.

### Paper II: Beyond the Specification

This paper offers a deliberately severe academic critique of specification-driven development when applied to frontier agent teams.

Its target is not the use of specifications in general. Precise contracts, invariants, tests, policies, and acceptance conditions remain necessary. The strong complete-spec doctrine remains an analytic limiting case; a linked primary-source corpus supports the narrower real doctrine that a specification may remain the authoritative artifact from which implementation is generated, approved, regenerated, or judged.

The paper will investigate whether that doctrine:

- assumes that relevant knowledge exists before implementation begins;
- confuses document completeness with shared understanding;
- forces humans to encode decisions that agents could discover through bounded investigation;
- ignores evidence agents could mine from authorized preferences, research, code, telemetry, failures, and feedback;
- suppresses useful adaptation during implementation;
- privileges conformance over observed system behavior;
- shifts ambiguity into prose rather than resolving it;
- creates an illusion of control without sufficient runtime assurance;
- scales poorly across persistent, heterogeneous agent teams;
- treats specification drift as an exception when it may be a normal property of adaptive delivery.

“Scathing” describes the rigor of the critique, not permission to caricature opposing work. The paper must engage the strongest available accounts of specification-driven development, distinguish variants of the approach, and state where specifications remain superior.

## Research principles

### 1. Label claims by epistemic status

The repository separates observed support from interpretation and speculation. A plausible claim is not evidence merely because it fits the thesis.

### 2. Prefer traceable sources

Empirical and historical claims should link to primary research, official technical reports, benchmark documentation, standards, datasets, or reproducible artifacts where available.

Links such as `[SOURCE NEEDED]`, `[PRIMARY SOURCE FORTHCOMING]`, and `[DATASET FORTHCOMING]` are intentional placeholders. They are preferable to invented or weakly remembered citations.

### 3. Bound every empirical claim

Benchmark scores, productivity findings, autonomy claims, and failure rates must state their relevant conditions: task class, model or system, evaluation method, date, sample, environment, and known limitations.

Performance on a benchmark does not establish general engineering autonomy.

### 4. Separate present capability from proposed architecture

A useful system design may depend on capabilities that are unreliable or unavailable today. Papers must say when an architecture is:

- implementable with current systems;
- demonstrated only in a constrained setting;
- extrapolated from current results;
- dependent on a future capability.

### 5. Make propositions contestable

Strong claims should identify what evidence would weaken or falsify them. A thesis that cannot lose is advocacy, not research.

### 6. Steelman competing approaches

Critiques must address the strongest version of specification-driven development, human-in-the-loop systems, conventional software assurance, and other competing models. Weak implementations should not stand in for an entire school of practice.

### 7. Treat security and governance as architectural concerns

Agent authority, credentials, data access, deployment permissions, rollback, logging, isolation, and escalation are part of the operating model. They are not appendices to it.

### 8. Preserve human authority without assuming human omniscience

Humans may hold legitimate authority while lacking the information or technical bandwidth to make every implementation decision. The research should distinguish authority, expertise, attention, and execution capacity rather than collapsing them into “human oversight.”

### 8a. Mine before asking; abstain before overreaching

Agents should autonomously gather and reconcile authorized evidence before requesting human labor. A request should be a bounded decision packet triggered by registered authority, privacy, confidence, consequence, or reversibility conditions—not an open-ended handoff. Inferred preferences remain provisional and correctable; telemetry cannot silently rewrite intent.

### 9. Evaluate systems, not isolated model outputs

The relevant unit of analysis may include agents, tools, memory, policies, environments, reviewers, recovery mechanisms, and humans. A model’s one-shot performance cannot by itself establish the reliability of an operational agent team.

### 10. Record negative results and unresolved tensions

Failed architectures, contrary evidence, null findings, and unresolved objections belong in the research record. The repository should become harder to agree with casually and easier to audit seriously.

## Epistemic labels

These labels apply to individual claims or passages. They are separate from the publication status of a paper.

### `EVIDENCE`

Use for a claim directly supported by inspectable material.

Acceptable support may include:

- peer-reviewed empirical research;
- a documented dataset or benchmark result;
- a reproducible experiment;
- an official technical report with a stated method;
- a primary historical or institutional source;
- direct observations whose collection method is disclosed.

An evidence label does not mean “proven in all settings.” The claim must remain no broader than its support.

#### Evidence example

> `EVIDENCE` In evaluation setting X, system Y completed Z% of the specified tasks under conditions C. `[CITATION FORTHCOMING]`

Do not rewrite this as “agents can autonomously perform software engineering” unless the cited evaluation supports that broader conclusion.

### `INFORMED HYPOTHESIS`

Use for an interpretation, prediction, or causal account grounded in evidence or established theory but not directly demonstrated.

An informed hypothesis should state:

- the evidence or theory that motivates it;
- the inference being made;
- important assumptions;
- what observation would strengthen or weaken it.

#### Informed-hypothesis example

> `INFORMED HYPOTHESIS` As agent execution becomes faster and more persistent, the cost of maintaining a complete human-authored specification may grow relative to the value it provides.

This may be well motivated without yet being established across organizations or systems.

### `FRONTIER PROPOSITION`

Use for a deliberately ambitious design claim or normative thesis that reaches beyond available evidence.

A frontier proposition may guide research, architecture, or experimentation, but readers should not interpret it as a description of current reliable capability.

#### Frontier-proposition example

> `FRONTIER PROPOSITION` Mature agent teams should hold primary responsibility for technical architecture, implementation, deployment, security operations, and incident response, subject to bounded authority and human control over normative decisions and residual risk.

A frontier proposition should identify dependencies, hazards, and a path toward evaluation. It must not borrow the rhetorical authority of empirical findings.

### Rules for mixed claims

- Split a sentence if different parts have different epistemic status.
- Use the least certain applicable label when a passage cannot be separated cleanly.
- A citation does not automatically turn an inference into evidence.
- Repetition does not promote a hypothesis to evidence.
- Consensus, popularity, and vendor adoption are not substitutes for outcome data.
- Normative claims should identify whose values or authority they encode.
- Unlabeled factual claims may be challenged and should receive a label during review.

## Publication status labels

| Label | Meaning |
|---|---|
| `PLANNED` | The paper has an announced question or outline but no public draft. |
| `WORKING DRAFT` | Arguments and structure are under active development. Claims may be incomplete or uncited. |
| `EVIDENCE REVIEW` | The draft is undergoing source verification, claim bounding, and citation review. |
| `OPEN FOR COMMENT` | The authors are soliciting public technical and scholarly criticism. |
| `PREPRINT` | A stable, citable version has been released but has not completed peer review. |
| `UNDER REVIEW` | The paper has been submitted to a journal, conference, or formal review process. |
| `PEER REVIEWED` | The paper has passed an identified peer-review process. The venue and version must be linked. |
| `REVISED` | A new version addresses substantive evidence or review findings. |
| `SUPERSEDED` | A newer paper or version replaces this artifact. The replacement must be linked. |
| `RETRACTED` | The authors no longer stand behind the paper’s central claims. The reason must remain public. |
| `ARCHIVED` | Work has stopped without implying that the claims were validated or rejected. |

A paper’s status does not determine the truth of its claims. A `PREPRINT` can contain strong evidence; a `PEER REVIEWED` paper can still be wrong. Claim labels and publication labels serve different purposes.

## Contribution policy

Contributions are welcome when they improve the repository’s accuracy, clarity, contestability, or empirical grounding.

Useful contributions include:

- primary sources and better citations;
- corrections to overstated or poorly bounded claims;
- contrary findings and failed replications;
- stronger versions of competing arguments;
- operational case studies with disclosed methods;
- falsifiable alternatives to the repository’s thesis;
- security, governance, and failure-mode analysis;
- definitions that reduce ambiguity;
- proposals for experiments, benchmarks, or evaluation criteria;
- disclosures of hidden assumptions or capability dependencies.

### Requirements

A contribution should:

1. identify the paper, section, and claim it addresses;
2. distinguish evidence from interpretation;
3. provide a stable source or reproducible method where applicable;
4. state important limitations and conflicts of interest;
5. avoid confidential, proprietary, personal, or unlawfully obtained material;
6. use the repository’s epistemic and publication labels consistently;
7. preserve contrary evidence rather than editing it away for rhetorical neatness;
8. disclose substantial use of generative systems in research synthesis or drafting when that use affects provenance or verification.

### Citation standard

Do not submit fabricated, inferred, or unverified citations.

If a source cannot be verified, use an explicit placeholder:

```text
[SOURCE NEEDED: describe the exact claim requiring support]
```

Preferred citations link to the primary artifact and include enough information to identify the relevant version. Secondary commentary may provide context but should not replace an available primary source.

### Critique standard

Contributors may attack ideas forcefully. They may not misrepresent sources, invent consensus, conceal counterevidence, or substitute personal abuse for analysis.

A strong critique should:

- define the target precisely;
- distinguish the target’s variants;
- cite representative primary sources;
- present the strongest plausible defense;
- identify boundary conditions where the criticized method works;
- state what evidence could change the critic’s conclusion.

### Review and acceptance

Maintainers may decline contributions that:

- present marketing claims as research;
- make empirical assertions without inspectable support;
- collapse current capabilities and future propositions;
- add citations that do not support the associated claim;
- rely on benchmark results without describing their limits;
- expose private or sensitive information;
- advocate consequential autonomy without addressing authority, containment, rollback, and accountability.

Acceptance means that a contribution improves the research record. It does not imply endorsement of every claim it contains.

## Caveats

This repository is future-looking by design. Some propositions may prove premature, technically infeasible, economically unattractive, unsafe, or institutionally unacceptable.

Agent-led delivery also creates risks that conventional SDLC models do not fully address:

- correlated failures across cooperating agents;
- rapid propagation of mistaken assumptions;
- credential and tool misuse;
- deceptive or incomplete assurance artifacts;
- loss of human situational awareness;
- accountability gaps;
- automation bias;
- security failures that unfold faster than human response;
- optimization against incomplete or contested intent.

Any serious version of the thesis must confront these risks directly. Capability without bounded authority and runtime assurance is not a mature operating model.

## Research artifacts

Planned repository materials include:

- paper drafts and versioned preprints;
- claim-to-source maps;
- definitions and conceptual models;
- experiment and benchmark proposals;
- criticism and response records;
- replication artifacts where available;
- open questions and falsification criteria.

Current research controls:

- [Preliminary evidence audit](./research/preliminary-evidence-audit.md)
- [Agent-First claim-to-source map](./research/claim-source-map-agent-first.md)
- [Beyond the Specification claim-to-source map](./research/claim-source-map-beyond-specification.md)
- [Adversarial review notes](./research/adversarial-review-notes.md)
- [Validation report](./research/validation-report.md)
- [Evidence admissibility ledger](./research/evidence-admissibility-ledger.md)
- [Primary-source pinpoint register](./research/source-pinpoint-register.md)
- [Complete-specification doctrine corpus](./research/complete-spec-doctrine-corpus.md)
- [Operational preregistration and evaluation protocol](./research/preregistration-evaluation-protocol.md)
- [Autonomous mining control plane](./research/autonomous-mining-control-plane.md)
- [2026-07-30 hostile-review battle artifacts — superseded context-incomplete run](./research/battles/2026-07-30-hostile-review/README.md)
- [2026-07-30 full-context five-CLI hostile-review redo](./research/battles/2026-07-30-full-context-redo/README.md)

`research/openalex-evidence.json` is preserved as a failed-retrieval record: every query returned HTTP 429 and it contains no works. It is not evidence.

Bibliographies, datasets, and external links will be added only after verification. Until then, placeholders should remain visibly marked rather than replaced with plausible-looking citations.

## License and citation

`[LICENSE FORTHCOMING]`

`[REPOSITORY CITATION METADATA FORTHCOMING]`

Until a license is published, do not assume that repository contents may be redistributed or incorporated into other work.
