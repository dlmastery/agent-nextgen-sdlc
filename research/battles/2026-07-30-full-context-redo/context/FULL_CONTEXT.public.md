===== CONTEXT FILE: PROJECT-CONTEXT.md =====

# Project and task context

## Project

**Agent-NextGen SDLC Academic Research and White-Paper Battle**  
**Repository:** `[REDACTED_HOME]/Desktop/agent-nextgen-sdlc`  
**Public destination:** `https://github.com/dlmastery/agent-nextgen-sdlc`

Objective: develop a rigorous public research program for software delivery in which AI agents lead technical execution while humans retain product intent, taste, private context, normative authority, and appropriately allocated responsibility for residual risk.

Planned papers:

1. **Agent-First, Human-Second**
2. **Beyond the Specification** — critique and boundary analysis of specification-driven development for frontier agent teams

## Current task evidence recovered from the durable portfolio ledger

Completed or materially advanced before this redo:

- README thesis, scope, epistemic labels, and contribution rules.
- OpenAlex retrieval attempt; the artifact contains HTTP 429 failures and is not evidence.
- Differentiated research and editorial lanes.
- Claim-to-source maps.
- Current paper drafts, explicitly non-peer-reviewed working drafts.
- Primary-source pinpoint work.
- An operational preregistration/evaluation protocol.
- A source-defined proponent/doctrine corpus for Paper II.
- Adversarial source, citation, claim-bounding, and falsifiability review.

Still open before scholarly/preprint release:

- license and citation metadata;
- independent scholarly/method review;
- study-specific frozen Threshold Registry;
- any remaining blocked source pinpoints;
- enforcement of release gates against the current text.

## Snapshot rule

The source checkout contains uncommitted follow-on research changes. The battle snapshot deliberately includes those current files, not merely public commit `26b01c6`. Review the material in `FULL_CONTEXT.md` as the authoritative current state. Do not call a finding unresolved merely because it was unresolved in an older public snapshot; verify the current text.


===== CONTEXT FILE: SNAPSHOT-PROVENANCE.md =====

# Snapshot provenance

- Run: `agent-nextgen-sdlc-battle-redo-20260730T030619Z`
- Created: `2026-07-30T03:06:19Z`
- Source repository: `[REDACTED_HOME]/Desktop/agent-nextgen-sdlc`
- Source HEAD before snapshot: `26b01c66c383a5fb61de741edc2bfb729ef7c973`
- Isolated snapshot commit: `d8eb88808868572ef27d7342a2a8ba4fd010b4d5`
- Snapshot includes the source checkout's current tracked modifications and untracked research files.
- All reviewers must treat the isolated snapshot as read-only.

## Source checkout status at capture

```text
## main...origin/main
 M README.md
 M papers/agent-first-human-second.md
 M papers/beyond-the-specification.md
 M research/adversarial-review-notes.md
 M research/claim-source-map-agent-first.md
 M research/claim-source-map-beyond-specification.md
 M research/validation-report.md
?? research/complete-spec-doctrine-corpus.md
?? research/preregistration-evaluation-protocol.md
?? research/source-pinpoint-register.md
```


===== CONTEXT FILE: USER-BRIEF.md =====

# User brief — controlling instructions

## Primary task

Act as a hostile but academically fair reviewer of the repository's **current** thesis and planned papers. Inspect the files directly. Identify:

- unsupported inferential leaps and overstrong epistemic labels;
- conceptual ambiguities and constructs lacking operational definitions;
- missing contrary, adjacent, and constitutive literature;
- benchmark misuse risks, including construct validity, contamination, selection, scaffold/tool-budget differences, pass@k, hidden human labor, temporal instability, and transfer to production;
- governance and accountability problems, including authority, responsibility, liability, affected publics, labor, deskilling, environmental cost, moral crumple zones, meaningful control, contestability, auditability, privacy, security, incident response, and correlated assurance failure;
- conditions that would falsify or materially narrow **each** central thesis and major sub-thesis;
- internal inconsistencies among README, papers, maps, ledger, corpus, protocols, review notes, and validation claims.

Provide actionable review notes ordered by release severity, exact file and line references, a steelman of the strongest opposing position, and repaired wording for each central thesis, abstract-level conclusion, and especially problematic passages.

Do not edit, create, delete, stage, commit, or push anything in the snapshot repository.

## Redo requirement

A previous run is rejected because it did not demonstrably pass the complete user and repository context to every CLI. This run must:

1. give every contender the identical `FULL_CONTEXT.md` payload;
2. require every contender to report the context SHA-256 it received;
3. preserve each contender's complete stdout/event stream and stderr in `raw/` logs;
4. retain failed and placeholder attempts rather than counting them as participation;
5. use current live web research and inspect original/primary sources;
6. treat snippets and inaccessible/licensed sources as discovery only;
7. produce a final dossier now, not a plan or promise.

## Evidence requirements

- At least 15 verifiable sources per contender for a substantial review.
- Prioritize original papers, official standards/law, benchmark papers/cards, source repositories, and primary artifacts.
- For every source: title, author/organization, date, DOI or stable URL, source type, exact claim supported, inspection status, and transfer caveat.
- At least 3 serious disconfirming sources or counterarguments.
- Flag preprints, vendor reports, practitioner articles, dynamic pages, licensed texts, and inaccessible sources accurately.
- Do not infer present enterprise autonomy from coding benchmarks.
- Do not invent numerical decision thresholds; distinguish proposed study design from evidence-backed margins.

## Required output

A. Verdict  
B. Top release-blocking findings table  
C. Thesis-by-thesis review and falsifier table  
D. Missing/contrary literature ledger  
E. Benchmark and methods audit  
F. Governance/accountability/security audit  
G. Repaired wording blocks  
H. Internal contradiction and source-attribution audit  
I. Strongest opposing position  
J. Residual uncertainty and prioritized research plan


===== CONTEXT FILE: USER-CONTEXT.md =====

# User-provided thesis and teaming context

The user is pursuing an **agent-first, human-second next-generation SDLC** research program, not a generic AI coding-assistant essay.

Relevant durable preferences and premises supplied by the user:

- The intended frontier operating model is L5/partial-L6 symbiotic teaming with shared goals and state, dynamic roles, calibrated trust, co-adaptation, and safe co-construction.
- “Human-second” concerns execution order and role allocation, not moral worth or automatic removal of human authority.
- The user values a plan → research → implement → verify → revise loop, sparse human selection among complete options, and interruption only for material uncertainty, blockers, high risk, or inaccessible private context.
- Agent claims must be evaluated at the joint-system level: models, scaffolds, tools, memory, policies, environments, evaluators, humans, organizations, and recovery mechanisms.
- “Tracked” never means “active.” Process liveness, durable artifacts, real execution, and verification are separate facts.
- Heterogeneous reviewers must independently use current research before synthesis; correlated agreement is not evidence.
- Failed, placeholder, stale, or unsupported outputs must be relaunched or rejected rather than counted as participation.
- Benchmark results must not be transferred directly to reliable enterprise autonomy.
- The intended public home is the `dlmastery/agent-nextgen-sdlc` GitHub repository.

Treat these as the motivating context to evaluate, not as facts that the papers have established. A hostile review should test whether the repository operationalizes and supports these ideas rather than silently replacing them with ordinary human-in-the-loop assistant framing.


===== REPOSITORY FILE: README.md =====

# Agent-NextGen SDLC

> A public research repository on software delivery when AI agents lead execution and humans retain intent, taste, normative authority, and responsibility for residual risk.

**Repository status:** Research in progress  
**Publication status:** Working papers, not peer reviewed  
**Intended audience:** Researchers, technical leaders, safety and security practitioners, and teams studying agent-led software delivery

## Purpose

This repository examines a future software development lifecycle in which capable AI agents are the primary technical actors.

The central question is no longer how agents can assist developers. It is how software organizations should operate when agents can lead technical architecture, implementation, verification, deployment, security work, and production operations across long-running, nested workflows.

Humans remain indispensable, but their role changes. They contribute:

- product intent and situated knowledge;
- taste, judgment, and priorities;
- private organizational and user context;
- normative authority over acceptable outcomes;
- approval for consequential or irreversible actions;
- ownership of residual risk.

The repository develops this thesis through research papers, conceptual models, critiques, and testable propositions. It is intended to make strong claims inspectable, not to present speculation as settled fact.

## Thesis

The next-generation SDLC will be agent-first and human-second in execution order, but not in moral or institutional authority.

In this model:

1. Humans establish intent, constraints, values, and risk tolerance.
2. Agent teams translate that intent into architectures, plans, software, tests, deployments, security controls, and operational responses.
3. Agents evaluate and revise one another through nested execution and assurance loops.
4. Humans intervene where product meaning, taste, private context, normative judgment, or unacceptable residual risk requires them.
5. Runtime evidence feeds back into the system’s understanding of intent and into subsequent technical decisions.

This is not a proposal to remove humans from software delivery. It is a proposal to stop treating the human-authored specification as the permanent center of the process.

A static specification becomes increasingly inadequate when agent teams can discover constraints, negotiate tradeoffs, test alternatives, and respond to runtime conditions faster than a document can be rewritten. The replacement is not “no specification.” It is a continuous relationship among three changing objects:

- **Living intent:** the current goals, constraints, priorities, prohibitions, and unresolved product judgments.
- **Living blueprint:** the agents’ inspectable technical model of the system, including architecture, assumptions, interfaces, controls, tests, and deployment strategy.
- **Runtime assurance:** evidence from execution, evaluation, observability, security analysis, incidents, and production behavior.

These objects must remain traceable to one another. A system should be able to explain which intent authorized a technical decision, which blueprint encoded it, and which runtime evidence supports or challenges it.

## Scope

This repository studies:

- agent-led technical architecture and implementation;
- multi-agent planning, delegation, review, and escalation;
- autonomous testing, deployment, security, and operations;
- human authority in systems where humans are no longer the main executors;
- nested high-autonomy teaming loops;
- continuous intent capture and revision;
- executable and inspectable technical blueprints;
- runtime assurance and evidence-backed release decisions;
- trust calibration, failure containment, reversibility, and accountability;
- the limits of specification-driven development for frontier agent teams;
- organizational and governance changes required by agent-led delivery.

The repository uses **L5** and **partial-L6** as provisional shorthand for high-autonomy teaming arrangements. These labels do not imply an accepted industry standard unless a paper explicitly cites one. Each paper must define the autonomy, authority, supervision, persistence, and escalation properties it assigns to those terms.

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
- nested L5 and partial-L6 teaming loops;
- technical delegation, peer review, adversarial checking, and escalation;
- living intent, living blueprints, and runtime assurance;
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

**Example**

> `EVIDENCE` In evaluation setting X, system Y completed Z% of the specified tasks under conditions C. `[CITATION FORTHCOMING]`

Do not rewrite this as “agents can autonomously perform software engineering” unless the cited evaluation supports that broader conclusion.

### `INFORMED HYPOTHESIS`

Use for an interpretation, prediction, or causal account grounded in evidence or established theory but not directly demonstrated.

An informed hypothesis should state:

- the evidence or theory that motivates it;
- the inference being made;
- important assumptions;
- what observation would strengthen or weaken it.

**Example**

> `INFORMED HYPOTHESIS` As agent execution becomes faster and more persistent, the cost of maintaining a complete human-authored specification may grow relative to the value it provides.

This may be well motivated without yet being established across organizations or systems.

### `FRONTIER PROPOSITION`

Use for a deliberately ambitious design claim or normative thesis that reaches beyond available evidence.

A frontier proposition may guide research, architecture, or experimentation, but readers should not interpret it as a description of current reliable capability.

**Example**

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

`research/openalex-evidence.json` is preserved as a failed-retrieval record: every query returned HTTP 429 and it contains no works. It is not evidence.

Bibliographies, datasets, and external links will be added only after verification. Until then, placeholders should remain visibly marked rather than replaced with plausible-looking citations.

## License and citation

`[LICENSE FORTHCOMING]`

`[REPOSITORY CITATION METADATA FORTHCOMING]`

Until a license is published, do not assume that repository contents may be redistributed or incorporated into other work.

===== REPOSITORY FILE: papers/agent-first-human-second.md =====

# Agent-First, Human-Second

**Status:** `WORKING DRAFT`  
**Review status:** Not peer reviewed; conceptual and evidence review in progress  
**Draft date:** 2026-07-30  
**Evidence map:** [`../research/claim-source-map-agent-first.md`](../research/claim-source-map-agent-first.md)  
**Adversarial review:** [`../research/adversarial-review-notes.md`](../research/adversarial-review-notes.md)

**Source pinpoints:** [`../research/source-pinpoint-register.md`](../research/source-pinpoint-register.md)

**Evaluation protocol:** [`../research/preregistration-evaluation-protocol.md`](../research/preregistration-evaluation-protocol.md)

## Abstract

This working paper develops a conditional operating model for software delivery in which AI agents lead bounded technical execution while humans and human institutions retain authority over product intent, contested values, deployment boundaries, exceptions, and acceptance of residual risk. It separates autonomy into proposal, decision, execution, assurance, release, recovery, and risk-acceptance authority rather than assigning a system one global level. The proposed model connects three continuously revised objects: living intent, an inspectable technical blueprint, and runtime assurance evidence. The paper does not claim that present agents reliably operate enterprise software without close supervision. Current evidence instead shows that measured coding performance depends on task construction, interfaces, scaffolds, environments, and evaluation horizons, while bounded human studies and security research identify comprehension, confidence, and tool-use risks. Agent-first delivery is therefore treated as a frontier proposition. A linked operational protocol specifies comparators, populations, metrics, observation periods, severe-tail rules, and decisions; task-specific numerical margins still require a timestamped Threshold Registry before confirmatory data collection.

## 1. Thesis and non-claim

> `FRONTIER PROPOSITION` In delivery settings where agent systems meet explicit capability, security, and assurance thresholds, agents may perform most bounded technical execution. Designated human institutions would retain authority over goals, constraints, deployment boundaries, exceptions, and acceptance of residual risk. This paper asks when that arrangement outperforms human-led and other hybrid alternatives.

“Human-second” refers to the allocation of technical execution, not to human worth, chronological precedence, accountability, or institutional rank. Humans may establish intent before any agent acts. Nor does the title imply that every technical decision is normatively neutral. Architecture, privacy, accessibility, security, labor, and distributional choices often encode values and therefore require explicit authority and escalation.

> `EVIDENCE` Existing coding benchmarks measure narrower systems and tasks than end-to-end software delivery. Original SWE-bench tested issue resolution in 12 Python repositories, and reported outcomes differed across evaluated model, retrieval, and scaffold setups ([Jimenez et al.](https://arxiv.org/abs/2310.06770v3)). SWE-agent's controlled ablations specifically found interface, command, feedback, and guardrail effects in its evaluated setting ([Yang et al.](https://arxiv.org/abs/2405.15793v3)). These studies do not demonstrate reliable architecture, deployment, security operations, incident response, or long-term ownership.

The proposal is not current universal readiness. It is governed by the linked protocol; no confirmatory claim is enabled until a primary stratum and numerical margins are frozen before data collection.

## 2. Research questions

1. Which technical activities can be delegated while preserving legitimate authority over intent, values, and residual risk?
2. How should proposal, decision, execution, assurance, release, recovery, and risk-acceptance authority be allocated?
3. Which traceability, containment, observability, privilege, and rollback mechanisms make agent-led execution governable?
4. When does human intervention improve outcomes, and when does it add latency without improving assurance?
5. Do nested planning, execution, review, and adversarial-assurance loops outperform single-agent or conventional human review?
6. How do autonomous-work duration and generated-change size affect human situation awareness and recovery?
7. For which task and consequence classes does agent-first delivery outperform human-led or continuously supervised alternatives?
8. What institutional records and arrangements keep responsibility assignable when execution is automated?

## 3. Definitions

**Agent-first execution.** Agents perform the majority of measured technical work and initiate most technical choices within explicitly delegated bounds. Heavy use of an assistant is not sufficient.

**Human-second.** Humans are not the default executor or reviewer of every bounded action, but retain specified authority and intervention roles.

**Living intent.** Versioned goals, priorities, constraints, prohibitions, unresolved judgments, and the identities authorized to change them.

**Living blueprint.** An inspectable model of architecture, assumptions, interfaces, controls, tests, deployment strategy, and unresolved technical choices.

**Runtime assurance.** Evidence from evaluation and operation, including checks, observations, incidents, security findings, and recovery outcomes. Runtime assurance is sampled and fallible; it does not establish every universal property.

**Meaningful human authority.** An identified decision-maker has timely decision-relevant evidence, competent advice, and enforceable powers to pause, reject, constrain, or reverse an action.

**Independent assurance.** Evaluation separated enough in incentives, context, permissions, implementation, and error sources to reduce common-mode failure. A second invocation of the same model is not independent by definition.

## 4. Current empirical boundary

### 4.1 Capability is a systems property

> `EVIDENCE` SWE-agent’s reported performance and ablations support evaluating coding capability as a property of a model–interface–tool–environment system, not a model in isolation ([Yang et al.](https://arxiv.org/abs/2405.15793v3)).

> `EVIDENCE` METR’s time horizon is the human-expert task duration at which an evaluated model-and-scaffold is predicted to succeed at a stated probability; it is not the wall-clock time an agent can safely work alone ([Kwa et al.](https://arxiv.org/abs/2503.14499v4)). In its dated Time Horizon 1.1 update, METR describes a suite emphasizing clean, self-contained, automatically scored work and warns that measurements above 16 hours are unreliable with that suite ([METR, 2026-01-29](https://metr.org/blog/2026-1-29-time-horizon-1-1/)).

These results justify bounded measurement, not claims of enterprise autonomy. Capability should be reported separately for task class, duration, novelty, tool authority, intervention rate, severe-failure rate, recovery, assurance independence, latency, and cost.

### 4.2 Human assistance results are mixed and bounded

> `EVIDENCE` In one randomized experiment, 95 professional programmers with Copilot completed a bounded JavaScript HTTP-server task 55.8% faster than controls ([Peng et al.](https://arxiv.org/abs/2302.06590v1)).

> `EVIDENCE` Other early-assistant studies found difficulty understanding and debugging suggestions or less-secure outcomes accompanied by greater confidence in security in their particular tasks and samples ([Vaithilingam et al.](https://doi.org/10.1145/3491101.3519665); [Perry et al.](https://doi.org/10.1145/3576915.3623157)).

These findings neither prove universal productivity nor universal harm. They motivate measuring review, correction, comprehension, and security costs together with generation speed.

### 4.3 Tool authority creates architectural risk

> `EVIDENCE` Indirect prompt injection is a demonstrated attack class for LLM-integrated applications that process attacker-controlled content and possess tools or privileges ([Greshake et al.](https://doi.org/10.1145/3605764.3623985)).

The relevance to software delivery is direct at the threat-model level: repositories, issues, dependencies, logs, websites, and documents may contain untrusted content. Exploitability remains system-specific.

## 5. Authority is multidimensional

A scalar “autonomy level” hides the distribution of power. The operating model should specify at least:

| Authority | Question | Example control |
|---|---|---|
| Proposal | Who may suggest a change? | Broad agent access to draft branches |
| Decision | Who selects among options? | Policy-bound agent or named product authority |
| Execution | Who may modify code or environments? | Scoped service identity and sandbox |
| Assurance | Who may declare checks satisfied? | Separate evaluator and immutable evidence |
| Release | Who may expose consequences? | Protected deployment gate |
| Recovery | Who may isolate, suspend, or roll back? | Independent break-glass mechanism |
| Risk acceptance | Who may accept unresolved risk? | Named accountable institution/person |

> `INFORMED HYPOTHESIS` Multidimensional allocation will contain failure better than a single global autonomy setting because it permits high proposal or execution autonomy without automatically granting release or risk-acceptance authority.

This hypothesis fails if scalar policies produce equal or better outcomes with less complexity.

## 6. The three-object control architecture

### 6.1 Living intent

Intent contains normative commitments and unresolved questions. Agents may identify contradictions and propose revisions, but telemetry cannot silently redefine goals.

> `FRONTIER PROPOSITION` Runtime evidence may challenge an assumption or motivate an intent-change proposal, but changes to goals, prohibitions, or risk tolerance require an authorized decision and recorded rationale.

### 6.2 Living blueprint

The blueprint records the agents’ current technical model, including assumptions and uncertainty. It differs from a static design document only if it is continuously reconciled with implementation and evidence, versioned, machine-inspectable where possible, and governed by explicit authority rules. This paper does not claim conceptual novelty merely from renaming an evolving specification.

### 6.3 Runtime assurance

NIST SSDF recommends protected environments, integrity, provenance, change tracking, testing, and vulnerability response ([NIST SP 800-218](https://doi.org/10.6028/NIST.SP.800-218)). SLSA provenance can describe how an artifact was produced ([SLSA v1.2](https://slsa.dev/spec/v1.2/provenance)), and OpenInference defines conventions for instrumented agent and tool traces ([OpenInference](https://arize-ai.github.io/openinference/spec/)).

> `EVIDENCE` NIST SSDF specifies recommended protection and secure-development outcomes; SLSA records selected artifact-production provenance; and OpenInference standardizes selected instrumented spans. None of these sources demonstrates complete attribution, complete reconstruction, or improved incident outcomes.

> `INFORMED HYPOTHESIS` Combining attributable identities, protected changes, evidence-producing tests, staged release, and observable tool execution will make agent-authored changes easier to contain and investigate.

Neither observability nor provenance proves correctness. Sensitive traces also create privacy and security risks.

## 7. Nested execution and assurance

A candidate loop is:

1. translate authorized intent into bounded work;
2. record assumptions and unresolved decisions;
3. delegate to specialized executors with least privilege;
4. run deterministic checks and independent evaluators where suitable;
5. escalate uncertainty, conflict, irreversibility, or authority-boundary crossings;
6. stage release and observe outcomes;
7. reconcile evidence with the blueprint and propose intent updates when warranted.

> `FRONTIER PROPOSITION` Nested review can replace some routine human technical review only where assurance independence is demonstrated, common-mode errors are measured, and humans retain effective intervention and recovery powers.

Separating capable execution from independently enforced safety envelopes and recovery is a `FRONTIER PROPOSITION`, not evidence. No source-backed Simplex analogy is used: the original substantive text remains inaccessible, and architecture and product decisions may lack a simple safe fallback.

## 8. Human roles and accountability

Humans may serve as sources of situated context, product-intent authorities, adjudicators of contested values, designers of delegation boundaries, exception resolvers, incident governors, and risk acceptors. Yet nominal approval is not meaningful control.

> `INFORMED HYPOTHESIS` Sparse strategic steering will outperform continuous micro-approval only when actions are bounded, observable, reversible, and independently checked.

Responsibility must not collapse onto a nominal approver. It should be allocated among organizations and natural persons according to authority, knowledge, control, and legal duty. Vendors, deployers, executives, control designers, operators, and assurance providers may each bear distinct responsibilities.

## 9. Counterarguments

**Humans cannot accept risks they no longer understand.** This is a boundary condition. The model fails if evidence cannot support timely comprehension and intervention.

**Multiple agents produce correlated confidence.** Agreed unless independence is engineered and measured. Model count is not assurance quality.

**Normative and technical decisions cannot be separated cleanly.** Agreed. The boundary is revisable; value-laden technical choices require escalation.

**Agent speed can outrun governance.** Human approval alone is inadequate at machine speed. Bounded permissions, automatic suspension, staged rollout, and independent recovery paths are required.

**Conventional review may be safer.** This is an empirical comparator, especially for unfamiliar, weakly observable, or high-consequence work.

## 10. Scope and limitations

This paper does not establish current readiness, legal compliance, universal economic advantage, safety in high-consequence domains, reliable interpretation of contested intent, independent peer-agent review, or a guaranteed autonomy timeline. Its sources are purposive rather than systematic. Benchmark and early-assistant results may not transfer to current systems or embedded organizational work.

## 11. Operational evaluation and rejection agenda

The [operational protocol](../research/preregistration-evaluation-protocol.md) defines `H`, `C`, `S`, and `A` arms; professional/system populations; T1–T4 strata; fidelity; formulas; protected-outcome noninferiority gates; randomization, matching, blinding, multiplicity, missingness, observation, severe-tail suspension, and AF1–AF6 decisions. Because numerical margins and samples are not frozen, this is an operational template, not a completed empirical preregistration.

- **AF1 — Strategic steering:** reject for a task class if continuous approval yields lower risk-adjusted loss without prohibitive latency.
- **AF2 — Traceability:** weaken if intent–blueprint–evidence links do not improve drift detection or resolution over simpler controls.
- **AF3 — Situation awareness:** weaken if recovery and comprehension remain stable as autonomous duration and change size increase.
- **AF4 — Authority decomposition:** weaken if scalar controls match safety and operability with lower complexity.
- **AF5 — Nested assurance:** weaken if gains vanish after controlling for compute, tests, and tools, or if correlated failures dominate.
- **AF6 — Comparative performance:** reject wherever matched agent-first systems are worse on quality, security, maintainability, recovery, total cost, or effective human control.

AF6 retains agent-first for a registered stratum only if strategically steered execution is noninferior on every protected outcome and meaningful human control, passes severe-tail rules, and improves a designated efficiency outcome by the frozen minimum effect. Any protected-margin breach, sentinel boundary, ineffective veto/recovery, or erased economic benefit rejects it for that stratum. No pooled average establishes universal superiority.

## 12. Conclusion

Agent-first delivery is not established fact. It is a conditional design proposition: separate technical execution from normative authority; bound privilege; preserve reversibility; produce attributable evidence; and test whether human intervention improves risk-adjusted outcomes rather than merely adding delay. The proposition deserves evaluation precisely because both optimistic benchmark extrapolation and reflexive human-approval requirements can create false confidence.


===== REPOSITORY FILE: papers/beyond-the-specification.md =====

# Beyond the Specification

## An Academic Critique of Specification-Driven Development for Frontier Agent Teams

**Status:** `WORKING DRAFT`  
**Review status:** Not peer reviewed; conceptual and evidence review in progress  
**Draft date:** 2026-07-30  
**Evidence map:** [`../research/claim-source-map-beyond-specification.md`](../research/claim-source-map-beyond-specification.md)  
**Adversarial review:** [`../research/adversarial-review-notes.md`](../research/adversarial-review-notes.md)

**Source pinpoints:** [`../research/source-pinpoint-register.md`](../research/source-pinpoint-register.md)

**Doctrine corpus:** [`../research/complete-spec-doctrine-corpus.md`](../research/complete-spec-doctrine-corpus.md)

**Evaluation protocol:** [`../research/preregistration-evaluation-protocol.md`](../research/preregistration-evaluation-protocol.md)

## Abstract

This working paper critiques an analytic limiting case of specification-driven development: the doctrine that a sufficiently complete human-authored specification should precede and principally govern software execution. A five-source primary/first-party doctrine corpus now establishes a narrower real position: specifications may be authoritative artifacts from which implementation is generated, approved, regenerated, or judged. The corpus does not establish a representative modern school demanding a frozen complete specification before every investigative execution; its strongest modern sources explicitly preserve iteration and feedback. The paper does not reject requirements, contracts, invariants, tests, interface descriptions, policies, formal models, or certification evidence. It asks whether specification completeness remains a sound control objective when persistent agent teams can investigate alternatives, discover constraints, and respond to execution evidence. Requirements-engineering literature recognizes tacit, conflicting, and evolutionary knowledge, while formal-methods cases show that precise specifications can expose errors and establish selected properties under explicit assumptions. Bounded agent studies show execution feedback can improve action without demonstrating persistent autonomous organizations. Agent-era claims remain hypotheses. A linked operational protocol compares complete-spec, strong iterative/spec-anchored, and layered living governance using protected outcomes and severe-tail rules; task-specific numerical margins still require a timestamped Threshold Registry before confirmatory data collection.

## 1. The target is a doctrine, not every specification

A specification may be prose, a contract, an invariant, a model, a test, an interface description, a safety constraint, or an acceptance condition. Criticizing all of these together would be incoherent.

The target here is narrow. The first definition remains an **analytic limiting case**, not a doctrine the [source corpus](../research/complete-spec-doctrine-corpus.md) shows a representative modern school to endorse:

> **Strong complete-spec doctrine:** humans can and should create a sufficiently complete governing representation before execution, and that representation should remain the primary controller of adaptive delivery. “Sufficiently complete” and “primary controller” still require operational definitions and direct endorsement evidence before this limiting case can be attributed to actual methods.

The corpus does support a related, attributable doctrine:

> **Specification-as-primary-controller doctrine:** the specification should remain the authoritative artifact from which implementation is generated, regenerated, approved, or judged, even though the specification may evolve through controlled feedback.

GitHub Spec Kit and Piskala explicitly frame specifications as primary/source artifacts and code as generated or subordinate output. Tessl requires stakeholder-approved specification before nontrivial implementation. Allegro advocates a living specification as source of truth while rejecting one-shot perfection. OMG MDA provides a bounded historical model-to-executable lineage. These positions are not interchangeable, and none licenses the stronger claim that all decision-relevant knowledge must be frozen before exploration.

> `INFORMED HYPOTHESIS` In persistent agent-led delivery, requiring humans to encode a sufficiently complete governing specification before execution may become a bottleneck or source of false confidence when decision-relevant knowledge emerges through implementation and operation.

> `FRONTIER PROPOSITION` The successor is not specification-free development but layered, traceable governance across living intent, executable constraints, technical models, constrained action, runtime evidence, and independent gates.

No verified primary source directly compares these operating models in persistent, repository-scale agent teams. The corpus establishes an opponent's doctrine, not its efficacy or the paper's critique. The paper’s central agent-era inference is not `EVIDENCE`.

## 2. Research questions

1. Which practices are grouped under specification-driven development, and which one is criticized?
2. What decision-relevant knowledge can be represented before execution, and what emerges through investigation?
3. When does conformance predict acceptable behavior, and when does it create only an appearance of control?
4. Does human specification maintenance become a bottleneck as agent execution and parallelism increase?
5. When is divergence harmful drift and when is it justified learning?
6. Which forms—contracts, invariants, policies, interfaces, tests, safety constraints, or regulated artifacts—remain indispensable?
7. Does layered living governance produce better risk-adjusted outcomes than strong specification-first practice?
8. Where does specification-first remain superior?

## 3. Taxonomy

**Spec-first.** A substantial specification precedes implementation.

**Spec-anchored.** A specification remains a principal coordination artifact but evolves with implementation.

**Specification-as-source.** Downstream artifacts are generated from or treated as subordinate to the specification.

**Formal specification.** A mathematically precise model used to state or reason about selected behavior or properties.

**Executable constraint.** A machine-checkable contract, invariant, test, policy, or acceptance condition.

**Completeness.** Not document length. Candidate dimensions include behavioral, interface, exception, decision, and traceability coverage. The paper cannot test its thesis until completeness has an operational measure.

**Discovery.** Decision-relevant information generated through prototyping, execution, testing, environmental inspection, or operation.

**Drift.** A changed relationship among intent, blueprint, implementation, and evidence. Drift is not inherently illegitimate.

## 4. The strongest case for specification

The strongest defender does not insist on a frozen prose document. The defender argues that explicit artifacts externalize intent, constrain unreliable generation, stabilize interfaces, preserve institutional memory, enable audit and testing, make disagreement visible, and support formal reasoning.

> `EVIDENCE` Requirements engineering has long been described as interleaved, iterative, human-centered, and evolutionary rather than a one-time capture phase ([Nuseibeh and Easterbrook](https://doi.org/10.1145/336512.336523)).

> `EVIDENCE` Parnas and Clements argue both that real projects cannot follow a perfectly rational derivation from complete requirements and that reconstructing disciplined artifacts supports review, testing, transfer, and maintenance ([Parnas and Clements](https://doi.org/10.1109/TSE.1986.6312940)).

> `EVIDENCE` Design by Contract makes preconditions, postconditions, and invariants explicit at module boundaries ([Meyer](https://doi.org/10.1109/2.161279)).

> `EVIDENCE` The seL4 work established machine-checked refinement from an abstract specification to an 8,700-line C microkernel under stated assumptions and exclusions ([Klein et al.](https://doi.org/10.1145/1629575.1629596)).

> `EVIDENCE` AWS engineers reported that TLA+ model checking exposed subtle design defects in internally described distributed systems, although the report was first-party and did not model complete products ([Newcombe et al.](https://doi.org/10.1145/2699417)).

These examples defeat any categorical anti-specification thesis. Specifications are especially defensible where properties are stable and formalizable, consequences are severe, interfaces cross organizations, implementation is irreversible, runtime experimentation is unsafe, or assurance obligations demand explicit evidence.

## 5. Relevant knowledge may not exist ex ante

> `EVIDENCE` Commissioners may be unable to state everything they know or want; implementation reveals relevant facts; environments change; and designers must backtrack ([Parnas and Clements](https://doi.org/10.1109/TSE.1986.6312940)).

> `EVIDENCE` Stakeholder goals can be tacit, distributed, conflicting, and changed by introduction of the system itself ([Nuseibeh and Easterbrook](https://doi.org/10.1145/336512.336523)).

> `EVIDENCE` In a survey spanning 228 companies in ten countries, respondents frequently reported incomplete or hidden requirements, communication flaws, moving targets, and underspecification among practical requirements problems ([Méndez Fernández et al.](https://doi.org/10.1007/s10664-016-9451-7)).

These sources do not prove that agent investigation solves the problem. They establish that prior completeness is often difficult and that requirements work is evolutionary.

> `INFORMED HYPOTHESIS` Requiring apparent completeness before bounded investigation may force premature decisions, hide uncertainty, or make early ignorance authoritative.

The objection is avoidable negligence: good requirements work might have found the missing constraint. The hypothesis therefore requires classification of discoveries into genuinely emergent information, foreseeable omissions, and implementation mistakes.

## 6. Completeness can relocate ambiguity

More prose can surface ambiguity, but it can also encode multiple plausible interpretations without resolving them. A document may be complete in sections and still fail semantically.

> `INFORMED HYPOTHESIS` Beyond a task-dependent threshold, additions to a prose specification will exhibit diminishing returns unless they improve independently measured semantic agreement, behavioral coverage, or decision traceability.

The appropriate dependent variables are not pages or tokens. They are disagreement, rework, escaped defects, exception coverage, and outcome quality. This hypothesis weakens if increasing verified completeness consistently improves outcomes without disproportionate delay.

## 7. Human specification bandwidth may become a bottleneck

Bounded coding agents revise actions through interface and execution feedback ([SWE-agent](https://arxiv.org/abs/2405.15793)). Reflexion stores textual reflections across attempts on bounded tasks ([Shinn et al.](https://proceedings.neurips.cc/paper_files/paper/2023/file/1b44b878bb782e6954cd888628510e90-Paper-Conference.pdf)). AgentCoder is an unreviewed preprint evaluated on HumanEval and MBPP code snippets; it separates generated programmer, test-designer, and test-executor roles, but its generated tests are not independent assurance ([Huang et al.](https://arxiv.org/abs/2312.13010)).

> `EVIDENCE` These systems demonstrate different mechanisms of within-evaluation action revision or across-attempt textual memory on bounded tasks. They do not establish durable learning, organization-level knowledge revision, or independent assurance.

> `INFORMED HYPOTHESIS` If persistent agent teams investigate and execute technical alternatives faster than humans can maintain a comprehensive governing document, forcing humans to pre-decide every technical question may reduce throughput without increasing legitimate control.

This claim must include specification, review, correction, and incident costs. It fails if spec-centric teams scale with stable human effort and superior risk-adjusted outcomes.

## 8. Conformance is not adequacy

Formal verification establishes correspondence to a model and selected properties under assumptions. It does not by itself establish that the model expresses every legitimate stakeholder goal or environmental fact. Conversely, observed runtime success samples visited conditions and cannot prove every universal or rare-event property.

> `INFORMED HYPOTHESIS` Formal conformance evidence and runtime observations answer partly different questions and have different limitations. This analytical synthesis requires a dedicated runtime-assurance source map before it can be promoted to `EVIDENCE`.

> `INFORMED HYPOTHESIS` Conformance plus independent runtime assurance will predict acceptable outcomes better than document conformance alone for uncertain, evolving systems.

This is not a claim that runtime verification replaces static specification. It is a layered assurance claim and needs comparative testing.

## 9. Drift requires classification

- **Unauthorized drift:** implementation violates an active constraint.
- **Epistemic revision:** evidence invalidates an assumption.
- **Intent revision:** an authorized institution changes goals or priorities.
- **Environmental drift:** operating conditions change.
- **Representation drift:** artifacts disagree without an authorized decision.

The strong complete-spec doctrine risks treating all divergence as failure. The opposite error treats every adaptation as learning. A legitimate process must distinguish the five and preserve authorization and rationale.

Runtime observations may motivate an intent-change proposal. They do not themselves authorize normative change.

## 10. Scaling across heterogeneous agent teams

Specifications can provide a shared coordination surface, stable boundaries, reproducibility, and inspectable intent. They can also produce divergent interpretations, stale local context, branch conflicts, duplicated investigation, and unclear authority when treated as a single oversized controller.

> `INFORMED HYPOTHESIS` A layered artifact system will coordinate heterogeneous agents better than one comprehensive prose specification when each layer has explicit semantics, versioning, authority, and reconciliation rules.

The hypothesis fails if the layered system becomes equally expensive, easier to manipulate, or more internally inconsistent.

## 11. Proposed layered alternative

1. **Living intent** controlled by legitimate authorities.
2. **Executable boundaries** where precision is possible: contracts, invariants, tests, policies, interfaces, and hazards.
3. **Living technical blueprint** recording architecture, assumptions, decisions, and uncertainty.
4. **Constrained action** through least privilege, sandboxes, staged change, and explicit escalation.
5. **Runtime assurance** from independent evaluation and operation.
6. **Traceable reconciliation** among intent, blueprint, implementation, and evidence.
7. **Uncertainty registers** that preserve unresolved questions instead of laundering them into confident prose.
8. **Versioned authority and evidence histories** for accountability and recovery.

> `FRONTIER PROPOSITION` This layered model should replace comprehensive frozen prose as the default primary controller for uncertain, reversible, and observable agent work.

The proposal itself can become bureaucratic, drift-prone, or vulnerable to agent manipulation. It is not established consensus.

## 12. Retention rule

Up-front rigor should increase with:

- consequence and irreversibility;
- stable, formalizable hazards;
- distance between authority holder and executor;
- multi-party, supplier, procurement, or regulatory boundaries;
- compositional proof obligations;
- weak independent runtime evaluation;
- inability to contain or roll back failure.

Adaptive execution is more defensible when:

- goals and actions are cheaply reversible;
- privileges are scoped and environments isolated;
- uncertainty is surfaced;
- evaluators are independent from implementers;
- changes and evidence remain traceable;
- normative conflict and consequential change trigger explicit gates.

FAA AC 20-115D, for example, recognizes DO-178C and related supplements as acceptable but not exclusive means of compliance; this supports precision about applicability rather than blanket claims that standards are universally binding ([FAA](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-115D.pdf)).

## 13. Counterarguments

**The critique attacks a waterfall caricature.** It does if it targets requirements engineering generally or converts “source of truth” into “frozen before learning.” The linked corpus now establishes real specification-as-source, prior-approval, spec-anchored, and model-as-source positions, while also documenting their iteration and feedback provisions. The strong complete-spec doctrine therefore remains an analytic limiting case; claims about actual proponents use the narrower specification-as-primary-controller definition.

**Agents need more specification, not less.** Often true. Unreliable agents benefit from stable interfaces, tests, safety constraints, and independent oracles. The dispute concerns concentration in a comprehensive human-authored ex ante controller, not the quantity of machine-checkable boundaries.

**Runtime evidence is too late.** Sometimes. Catastrophic, irreversible, or unobservable failures demand stronger prior assurance. The retention rule makes this a boundary condition.

**Living artifacts are specifications under another name.** Substantially true in the broad sense. The claimed distinction is distributed authority, explicit uncertainty, continuous reconciliation, and the absence of prior completeness as the central objective. If these cannot be operationally distinguished from strong evolving-spec practice, the novelty claim fails.

## 14. Limitations

This paper does not establish that specifications generally reduce quality; that SDD is uniform; that modern SDD requires frozen prior completeness; that runtime evidence replaces contracts or assurance cases; that adaptive agent teams are reliable; that agents can discover contested human values; that regulated artifacts may be omitted; or that the proposed system is cheaper or safer. The literature map and doctrine corpus are purposive, not systematic. Agent evidence comes from bounded tasks and frequently depends on explicit tests or evaluators.

## 15. Operational evaluation and rejection agenda

The [operational protocol](../research/preregistration-evaluation-protocol.md) defines `CS`, `IS`, and `LG`; verified completeness dimensions; professional/system populations; T1–T4 strata; discovery adjudication; formulas; protected-outcome noninferiority gates; randomization, observation, severe-tail suspension, and BS1–BS6 decisions. Because numerical margins and samples are not frozen, this is an operational template, not a completed empirical preregistration.

- **BS1 — Prior completeness:** weaken if increasing verified completeness consistently improves risk-adjusted outcomes without disproportionate delay.
- **BS2 — Discovery:** weaken if supposed emergent discoveries are mostly foreseeable omissions that competent specification work captures.
- **BS3 — Human bottleneck:** weaken if spec-centric teams sustain agent parallelism with stable or declining human effort.
- **BS4 — Control illusion:** weaken if runtime evidence adds little predictive or preventive value after controlling for specification quality.
- **BS5 — Layered alternative:** reject where it increases unauthorized drift, security failure, inconsistency, cost, or recovery time.
- **BS6 — High-assurance boundary:** retain strong specification-first methods where they yield superior assurance; weaken that boundary only if adaptive alternatives match assurance with less effort.

BS5 retains `LG` for a registered stratum only if it is noninferior on every protected outcome and improves a designated adaptation, traceability, recovery, or cost measure by the frozen minimum effect against both controls. It is rejected on drift, security, inconsistency, severe-tail, cost, or recovery margin breach; distinctiveness is rejected if blinded assessors cannot distinguish it from strong evolving-spec practice. High-assurance conclusions remain domain- and obligation-specific.

## 16. Conclusion

The intellectually defensible claim is not that specifications are obsolete. It is that prior completeness may be the wrong control objective for uncertain adaptive work. Specifications survive as contracts, invariants, interfaces, tests, hazards, formal models, and authoritative commitments. What should be contested is the concentration of governance in a comprehensive human-authored document whose apparent completeness can exceed the knowledge available when it is written. Whether layered living governance is better remains an empirical question—and one the proposed architecture must be allowed to lose.


===== REPOSITORY FILE: research/adversarial-review-notes.md =====

# Adversarial Review Notes

**Review date:** 2026-07-30  
**Decision:** Major revision; suitable only as `WORKING DRAFT — NOT PEER REVIEWED`

## Release-blocking conceptual issues

1. **Forecast presented as finding.** “The next-generation SDLC will be agent-first” lacks a population, timeline, capability threshold, adoption mechanism, and comparative outcome evidence. Recast it as a conditional proposition.
2. **Undefined capability transition.** Architecture, implementation, deployment, security operations, and incident response have different observability, reversibility, and failure costs. Evaluate them separately.
3. **Ceremonial human authority risk.** Authority is meaningful only if an identified institution has timely evidence, competent advice, and enforceable pause, rejection, restriction, and recovery powers.
4. **Moral crumple-zone risk.** “Humans own residual risk” may concentrate blame on nominal approvers. Allocate responsibility among deployers, executives, control designers, vendors, operators, and assurance providers according to authority, knowledge, control, and legal duties.
5. **Normative drift.** Telemetry may challenge assumptions; it must not rewrite goals, prohibitions, or risk tolerance without authorized revision and rationale.
6. **Conceptual relabeling.** Living intent, blueprint, tests, interfaces, and traceability may be an evolving specification system under new names. Define operational differences and admit overlap.
7. **Straw-opponent risk.** Requirements engineering and strong formal-methods traditions already include iteration, change, feedback, and selective formalization. Paper II must identify the exact doctrine and representative proponents it critiques.
8. **Correlated assurance.** Agents sharing model families, prompts, context, tools, or training data may repeat the executor’s error. More agents are not automatically more independent.

## Benchmark prohibitions

- Do not use SWE-bench as evidence of architecture, deployment, security, governance, or long-term ownership.
- Do not equate passing tests with semantic correctness.
- Do not compare benchmark versions, subsets, scaffolds, retries, or tool budgets as if they were identical.
- Do not equate pass@k or a 50% horizon with production reliability.
- Do not infer enterprise autonomy from curated, low-context tasks.
- Do not transfer early Copilot/Codex prevalence estimates to current repository agents.
- Report severe-tail outcomes, rollback failure, intervention burden, security regression, and total cost—not velocity alone.

## Missing literature lanes

The review recommends direct engagement, after source-level verification, with:

- Bainbridge, “Ironies of Automation,” DOI [10.1016/0005-1098(83)90046-8](https://doi.org/10.1016/0005-1098%2883%2990046-8).
- Woods and Hollnagel, *Joint Cognitive Systems*, DOI [10.1201/9781420005684](https://doi.org/10.1201/9781420005684).
- Elish, “Moral Crumple Zones,” DOI [10.17351/ests2019.260](https://doi.org/10.17351/ests2019.260).
- Amershi et al., “Guidelines for Human-AI Interaction,” DOI [10.1145/3290605.3300233](https://doi.org/10.1145/3290605.3300233).
- Paetsch, Eberlein, and Maurer on agile requirements, DOI [10.1109/ENABL.2003.1231428](https://doi.org/10.1109/ENABL.2003.1231428).
- Hall, “Seven Myths of Formal Methods,” DOI [10.1109/52.57887](https://doi.org/10.1109/52.57887).
- Assurance-case, professional-responsibility, labor, deskilling, and affected-public scholarship.

These entries are research candidates, not claim support until their original texts are inspected and mapped.

## Repaired central formulations

### Paper I

> `FRONTIER PROPOSITION` In delivery settings where agent systems meet explicit capability, security, and assurance thresholds, agents may perform most bounded technical execution. Designated human institutions would retain authority over goals, constraints, deployment boundaries, exceptions, and acceptance of residual risk. The relevant question is when this arrangement outperforms human-led and other hybrid alternatives.

### Paper II

> `INFORMED HYPOTHESIS` In persistent agent-led delivery, requiring humans to encode a sufficiently complete governing specification before execution may become a bottleneck or source of false confidence when decision-relevant knowledge emerges through implementation and operation.

> `FRONTIER PROPOSITION` The alternative is not specification-free development but layered, traceable governance across living intent, executable constraints, technical models, constrained action, runtime evidence, and independent gates.

## Falsification requirements

### Paper I should be rejected or narrowed for a task class if

- agent-led execution has worse blinded risk-adjusted outcomes than human-led or hybrid execution;
- severe or correlated failures dominate throughput gains;
- verification and incident costs erase productivity gains;
- humans cannot maintain timely comprehension and enforceable veto/recovery;
- assurance is less independent, reproducible, or attributable;
- performance collapses under novelty or distribution shift.

### Paper II should be rejected or narrowed where

- strong iterative or spec-anchored practice already supplies the proposed adaptation;
- explicit specification becomes more valuable as agent duration, parallelism, or novelty increases;
- specification maintenance costs less than agent-discovered ambiguity and rework;
- living artifacts increase unauthorized drift, correlated error, or accountability loss;
- high-assurance domains obtain better outcomes from ex ante formalization;
- the proposed artifacts cannot be distinguished operationally from evolving specifications.

## Publication posture

Keep all artifacts marked:

**WORKING DRAFT — NOT PEER REVIEWED — CONCEPTUAL AND EVIDENCE REVIEW IN PROGRESS**

Do not claim preprint status, systematic review, demonstrated superiority, legal compliance, or peer review.

## Fresh-context review of the materialized drafts

A fresh reviewer returned `STOP / MAJOR REVISION` for scholarly or preprint release while allowing the files to remain internal working drafts. Its ten concrete findings were:

1. the Paper II opponent was not source-defined and must remain an analytic limiting case;
2. a formal-versus-runtime synthesis was mislabeled as direct evidence;
3. the maps lack quotation/page/table/clause pinpoints and therefore do not yet satisfy the repository drafting gate;
4. proposed falsifiers lack operational metrics and should remain evaluation questions until preregistered;
5. SWE-bench cross-study variation must not be presented as controlled causation for every setup factor;
6. protection, observability, attribution, and reconstruction must be stated separately by source;
7. dynamic METR claims need a dated suite artifact;
8. SWE-agent, Reflexion, and AgentCoder use materially different correction/memory mechanisms;
9. AgentCoder must be identified as an unreviewed code-snippet-benchmark preprint with generated-test limitations;
10. omnibus source ranges in hypotheses must be decomposed into discrete motivating premises.

The working drafts and maps were repaired for findings 1, 2, and 5–10. Findings 3 and 4 were advanced on 2026-07-30 through source and evaluation controls:

- [`source-pinpoint-register.md`](./source-pinpoint-register.md) records exact quotation and page/table/clause support for 28 of 29 mapped paper entries. A public university-hosted IEEE scan cleared BS-S12 (Lehman). AF-S11 (Seto/Simplex) remains blocked because the publisher body is inaccessible and the discovered author-hosted copy is dead. METR claims used for release-stable evidence now rely on arXiv v4 and an official repository release commit; the exact live-page 16-hour threshold is excluded rather than laundered into an immutable claim.
- [`complete-spec-doctrine-corpus.md`](./complete-spec-doctrine-corpus.md) records five directly inspected, source-pinned proponent artifacts: GitHub Spec Kit, Tessl, Allegro, Piskala, and OMG MDA. It supports a narrower specification-as-primary-controller doctrine while showing that the strongest modern sources retain iteration and feedback; frozen prior completeness remains an analytic limiting case.
- [`preregistration-evaluation-protocol.md`](./preregistration-evaluation-protocol.md) operationalizes AF1–AF6 and BS1–BS6 with comparators, populations, task strata, formulas, protected-outcome noninferiority gates, observation periods, severe-tail suspension, multiplicity, missingness, and retain/narrow/reject decisions. It deliberately leaves task-specific numerical margins blank until investigators freeze a timestamped Threshold Registry before data collection.

These controls remove the Paper II corpus, BS-S12, and material dynamic-METR blockers for internal drafting. AF-S11 remains an inaccessible-source record but has been removed from both papers' evidence bridges, so no release claim depends on it. Scholarly/preprint release is still not cleared: remaining gates are independent scholarly/method review and, for confirmatory empirical claims, a selected design with a frozen task-specific Threshold Registry, exposure, instruments, systems, power analysis, and analysis code. The current protocol remains an operational template, not a completed preregistration.


===== REPOSITORY FILE: research/claim-source-map-agent-first.md =====

# Claim-to-Source Map: Agent-First, Human-Second

**Version and access date:** 2026-07-30  
**Status:** Working evidence map; not a systematic review; not peer reviewed. Exact quotation/page/table/clause records are in the [pinpoint register](./source-pinpoint-register.md). Thirteen of fourteen entries have verified pinpoints; AF-S11 remains blocked and is excluded from the argument bridge. AF-S4 now uses immutable arXiv and official repository records rather than the live-page threshold claim. This is not release clearance.

**Evaluation control:** The [operational protocol](./preregistration-evaluation-protocol.md) defines AF1–AF6 populations, comparators, metrics, threshold fields, observation periods, severe-tail rules, and decisions. Numerical fields must be frozen per task stratum before data collection.

## Use rule

`PASS` permits only the bounded claim shown. `QUALIFY` requires the stated transfer limit. `FAIL` blocks the broader claim. A citation supports a direct observation, not every inference placed beside it.

## Capability and evaluation

| ID | Status | Epistemic label and bounded claim | Primary source | Scope / prohibited overreach |
|---|---|---|---|---|
| AF-S1 | `QUALIFY` | `EVIDENCE` Original SWE-bench contained 2,294 issue-resolution tasks from 12 Python repositories; Claude 2 resolved 1.96% in the reported BM25-retrieval setup. | Jimenez et al., ICLR 2024, [arXiv v3](https://arxiv.org/abs/2310.06770v3), [OpenReview](https://openreview.net/forum?id=VTF8yNQM66) | Historical model and scaffold; not general SDLC autonomy or “unassisted” performance. |
| AF-S2 | `QUALIFY` | `EVIDENCE` In the reported original SWE-bench setup, SWE-agent with GPT-4 Turbo achieved about 12.5% pass@1, and interface ablations showed that commands, feedback, and guardrails affected performance. | Yang et al., NeurIPS 2024, [arXiv v3](https://arxiv.org/abs/2405.15793v3) | Does not establish enterprise autonomy, persistent teams, or a universal interface effect size. |
| AF-S3 | `QUALIFY` | `EVIDENCE` LiveCodeBench used newly published contest problems and temporal segmentation to reduce some risks of static benchmark contamination. | Jain et al., [arXiv v2](https://arxiv.org/abs/2403.07974v2), [official benchmark](https://livecodebench.github.io/) | Algorithmic tasks are not repository maintenance; “contamination-free” is not an absolute guarantee. |
| AF-S4 | `QUALIFY` | `EVIDENCE` METR defines a 50% task-completion horizon against human-expert task duration, not agent wall-clock autonomy; the metric is relative to a domain, task distribution, and baseliner skill/context and is harder to measure at longer horizons. | Kwa et al., [arXiv v4](https://arxiv.org/abs/2503.14499v4), pp. 1, 3–4, 10; official [Time Horizon 1.1 release commit](https://github.com/METR/eval-analysis-public/commit/52d6b564d243aeb7531f1cbdc7c33a5a2cc98aaf) | Model/scaffold/date/task-suite specific. The exact live-page “above 16 hours” threshold is not used as release-stable evidence; do not infer safe delegation or a failure mechanism. |

## Human performance and trust

| ID | Status | Epistemic label and bounded claim | Primary source | Scope / prohibited overreach |
|---|---|---|---|---|
| AF-S5 | `QUALIFY` | `EVIDENCE` In a randomized study of 95 professional programmers recruited through Upwork, Copilot users completed one bounded JavaScript HTTP-server task 55.8% faster. | Peng et al., [arXiv v1](https://arxiv.org/abs/2302.06590v1) | One greenfield task; no general quality, security, maintenance, or agent-first conclusion. |
| AF-S6 | `QUALIFY` | `EVIDENCE` A 20-participant study observed acceleration and exploration modes in early Copilot use. | Barke, James, and Polikarpova, [DOI](https://doi.org/10.1145/3586030), [arXiv v3](https://arxiv.org/abs/2206.15000v3) | Qualitative, small-sample inline-assistant study; not autonomous repository agents. |
| AF-S7 | `QUALIFY` | `EVIDENCE` In a 24-participant early-Copilot study, access did not necessarily improve completion time or success, and users had difficulty understanding and debugging suggestions. | Vaithilingam, Zhang, and Glassman, [DOI](https://doi.org/10.1145/3491101.3519665) | Does not establish a universal comprehension tax or current-agent performance. |
| AF-S8 | `QUALIFY` | `EVIDENCE` In a 47-participant study on five security tasks, users of a Codex-based assistant produced less-secure solutions overall and were more likely to believe their code was secure. | Perry et al., [DOI](https://doi.org/10.1145/3576915.3623157), [arXiv v3](https://arxiv.org/abs/2211.03622v3) | Older model and bounded tasks; does not isolate automation bias or estimate current prevalence. |
| AF-S9 | `QUALIFY` | `EVIDENCE` In a 199-participant experiment, cognitive-forcing interfaces reduced overreliance relative to simpler explanation designs, with usability and participant-heterogeneity trade-offs. | Buçinca, Malaya, and Gajos, [DOI](https://doi.org/10.1145/3449287), [arXiv](https://arxiv.org/abs/2102.09692v1) | General decision tasks, not software engineering; approval friction is not automatically beneficial. |

## Assurance, security, and control

| ID | Status | Epistemic label and bounded claim | Primary source | Scope / prohibited overreach |
|---|---|---|---|---|
| AF-S10 | `PASS/QUALIFY` | `EVIDENCE` Indirect prompt injection is an architectural attack class in which attacker-controlled content can influence an LLM-integrated application and, where tools or privileges exist, induce consequential actions. | Greshake et al., [DOI](https://doi.org/10.1145/3605764.3623985), [arXiv](https://arxiv.org/abs/2302.12173) | Threat existence passes; current prevalence and universal exploitability do not. |
| AF-S11 | `BLOCKED` | No substantive controller-separation wording is admissible until the primary full text is inspected. | Seto et al., [DOI](https://doi.org/10.1109/ACC.1998.703255); pinpoint register AF-S11 | Metadata only was verified. Software-agent transfer would remain an `INFORMED HYPOTHESIS`. |
| AF-S12 | `PASS` | `EVIDENCE` NIST SSDF 1.1 recommends protected environments, release integrity, provenance, change tracking, security testing, and vulnerability response. | Souppaya, Scarfone, and Dodson, [DOI](https://doi.org/10.6028/NIST.SP.800-218), [NIST](https://csrc.nist.gov/pubs/sp/800/218/final) | Voluntary, outcome-oriented guidance; no human-only authorship rule and no guarantee of security. |
| AF-S13 | `QUALIFY` | `EVIDENCE` OpenInference specifies OpenTelemetry-compatible conventions for observable LLM, agent, tool, retrieval, message, output, and related spans. | [Specification](https://arize-ai.github.io/openinference/spec/), [inspected commit](https://github.com/Arize-ai/openinference/tree/a1392c50d2d5b20fb805c195fb6006c80d5a6106/spec) | Instrumented/exposed data only; not complete reasoning, provenance, or assurance. |
| AF-S14 | `PASS/FAIL` | `EVIDENCE` SLSA v1.2 provenance describes where, when, and how an artifact was produced. | [SLSA provenance v1.2](https://slsa.dev/spec/v1.2/provenance) | Pass for artifact provenance; fail as proof of semantic correctness or safe behavior. |

## Inferences and propositions

| ID | Label | Claim | Motivating sources | Falsifier / weakener |
|---|---|---|---|---|
| AF-H1 | `INFORMED HYPOTHESIS` | Sparse strategic steering may outperform continuous micro-approval when actions are bounded, observable, reversible, and independently checked. | Design synthesis. AF-S5–S9 motivate attention to productivity, comprehension, confidence, and forcing-function trade-offs; AF-S10 and AF-S12–S14 motivate constraints and evidence. AF-S11 is excluded. No mapped study compares the operating models. | Matched studies show continuous approval produces lower risk-adjusted loss without prohibitive latency. |
| AF-H2 | `INFORMED HYPOTHESIS` | Human recovery may degrade as autonomous duration and change size increase unless awareness is actively maintained. | AF-S6–S9; adjacent supervisory-control theory remains transfer evidence | Controlled studies find stable comprehension and recovery across increased autonomous work. |
| AF-H3 | `INFORMED HYPOTHESIS` | Separating proposal, decision, execution, assurance, release, recovery, and risk acceptance may control failures better than a scalar autonomy level. | Design synthesis. AF-S10 motivates privilege-sensitive threat modeling; AF-S12–S14 motivate distinct protection, provenance, and observability functions. AF-S11 is blocked and excluded. No mapped study tests the decomposition. | Scalar policies match or exceed safety and operability with lower complexity. |
| AF-P1 | `FRONTIER PROPOSITION` | Agents may become primary bounded technical executors while legitimate human institutions retain normative and residual-risk authority. | All admissible entries in the map; AF-S11 excluded; no direct comparative proof | Agent-led systems fail to outperform matched human-led/hybrid systems on cost, quality, security, maintenance, recovery, and informed control. |
| AF-P2 | `FRONTIER PROPOSITION` | Living intent, inspectable blueprints, and runtime assurance should become a traceable control architecture for high-autonomy delivery. | AF-S10 and AF-S12–S14 plus design synthesis; AF-S11 excluded | The architecture adds bureaucracy without improving assumption-drift detection, containment, attribution, or outcomes. |

## Explicitly failed claims

- Present agents reliably support L5/L6 enterprise delivery.
- Benchmark success establishes architecture, deployment, security, or long-term ownership capability.
- A 50% METR horizon is a production reliability threshold.
- Peer-agent review is independent by default.
- Telemetry captures complete internal reasoning.
- Provenance proves safety.
- Existing evidence shows agent-first delivery is superior overall.


===== REPOSITORY FILE: research/claim-source-map-beyond-specification.md =====

# Claim-to-Source Map: Beyond the Specification

**Version and access date:** 2026-07-30  
**Status:** Working evidence map; not a systematic review; not peer reviewed. Exact quotation/page/table/clause records are in the [pinpoint register](./source-pinpoint-register.md). All fifteen entries now have verified pinpoints. The separate [doctrine corpus](./complete-spec-doctrine-corpus.md) maps five directly inspected proponent artifacts and their anti-strawman boundaries. This is not release clearance.

**Evaluation control:** The [operational protocol](./preregistration-evaluation-protocol.md) defines BS1–BS6 populations, comparators, metrics, threshold fields, observation periods, severe-tail rules, and decisions. Numerical fields must be frozen per task stratum before data collection.

## Target definition

This map does **not** attack requirements engineering, contracts, tests, formal specification, safety constraints, interface descriptions, or iterative specification. It tests an analytic limiting case: that humans can and should produce a sufficiently complete governing representation before execution and keep it as the primary controller of adaptive delivery. The [doctrine corpus](./complete-spec-doctrine-corpus.md) verifies a narrower real position—specification as the authoritative source from which implementation is generated, approved, or judged—but does not show a representative modern school demanding a frozen complete specification before every investigative execution.

## Source-backed opponent boundary

GitHub Spec Kit, Tessl, Allegro, Piskala, and OMG MDA provide a purposive five-source corpus spanning specification-as-source, strong prior approval, living spec-anchored practice, and bounded model-as-source refinement. These are first-party or primary doctrinal records, not evidence that the practices improve outcomes. Their strongest common claim concerns **artifact authority and implementation subordination**. Their explicit iteration and feedback provisions block attribution of **frozen prior completeness** to the corpus.

## Steelman: what specifications do well

| ID | Status | Epistemic label and bounded claim | Primary source | Scope / limit |
|---|---|---|---|---|
| BS-S1 | `PASS` | `EVIDENCE` Requirements engineering supports analysis, validation, design, and verification while remaining interleaved, iterative, human-centered, and evolutionary. | Nuseibeh and Easterbrook, [DOI](https://doi.org/10.1145/336512.336523), [primary PDF](https://www.cs.toronto.edu/~sme/papers/2000/ICSE2000.pdf) | Roadmap/synthesis, not a controlled process comparison. |
| BS-S2 | `PASS` | `EVIDENCE` Explicit artifacts can support review, testing, knowledge retention, and coordination even though real projects cannot be derived perfectly from complete requirements. | Parnas and Clements, [DOI](https://doi.org/10.1109/TSE.1986.6312940), [primary PDF](https://users.ece.utexas.edu/~perry/education/SE-Intro/fakeit.pdf) | Analytical and experience-based, not randomized evidence. |
| BS-S3 | `PASS` | `EVIDENCE` Preconditions, postconditions, and invariants make module obligations explicit. | Meyer, “Applying Design by Contract,” [DOI](https://doi.org/10.1109/2.161279) | Module obligations do not capture all stakeholder intent or environmental behavior. |
| BS-S4 | `PASS` | `EVIDENCE` The seL4 work established machine-checked refinement from an abstract specification to an 8,700-line C microkernel under stated assumptions and exclusions. | Klein et al., [DOI](https://doi.org/10.1145/1629575.1629596), [primary paper](https://trustworthy.systems/publications/nicta_full_text/1852.pdf) | Exceptional high-assurance system; conformance to a model is not proof that the model contains every desired real-world property. |
| BS-S5 | `QUALIFY` | `EVIDENCE` AWS engineers reported TLA+ model checking exposed subtle design errors and supported safer optimization across ten internally described systems. | Newcombe et al., [DOI](https://doi.org/10.1145/2699417), [author manuscript](https://lamport.azurewebsites.net/tla/formal-methods-amazon.pdf) | First-party industrial report; models critical algorithms, not complete products. |
| BS-S6 | `QUALIFY` | `EVIDENCE` FAA AC 20-115D recognizes DO-178C and supplements, including DO-333, as acceptable but not exclusive means of compliance. | [FAA AC 20-115D](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-115D.pdf) | Do not call DO-178C a universally binding regulation; detailed obligations require licensed text and applicability analysis. |
| BS-S7 | `QUALIFY` | `EVIDENCE` METR's versioned study says all evaluated tasks are automatically scorable; this reduces open-endedness and the need for value judgments, while realistic work often lacks automatic scoring and adds agents, constraints, dynamic environments, and high-reliability requirements. | Kwa et al., [arXiv v4](https://arxiv.org/abs/2503.14499v4), PDF pp. 9 and 19 | Immutable support replaces the live-page wording. It does not establish that the suite represents economically valuable labor or that automated scoring is independent assurance. |

## Evidence against a strong complete-spec doctrine

| ID | Status | Epistemic label and bounded claim | Primary source | Scope / limit |
|---|---|---|---|---|
| BS-S8 | `PASS` | `EVIDENCE` Commissioners may be unable to state everything they know or want; implementation reveals relevant facts; external changes invalidate decisions; and designers backtrack. | Parnas and Clements, [DOI](https://doi.org/10.1109/TSE.1986.6312940) | The authors still defend disciplined reconstruction and documentation. |
| BS-S9 | `PASS` | `EVIDENCE` Stakeholder goals can be tacit, distributed, conflicting, and changed by the system itself, making requirements work lifecycle-wide rather than one-time capture. | Nuseibeh and Easterbrook, [DOI](https://doi.org/10.1145/336512.336523) | Conceptual synthesis; not a quantified process comparison. |
| BS-S10 | `PASS` | `EVIDENCE` In a survey of 228 companies in ten countries, respondents frequently reported incomplete/hidden requirements, communication flaws, moving targets, and underspecification among important RE problems. | Méndez Fernández et al., [DOI](https://doi.org/10.1007/s10664-016-9451-7), [preprint](https://arxiv.org/abs/1611.10288) | Reported practitioner experience, heterogeneous sample, no causal proof that an adaptive method solves these problems. |
| BS-S11 | `PASS` | `EVIDENCE` Royce’s 1970 paper called the straightforward sequential implementation risky and advocated feedback and an early pilot; it was not an endorsement of naïve one-pass waterfall. | Royce, [primary PDF](https://www.cs.umd.edu/class/spring2003/cmsc838p/Process/waterfall.pdf) | Historical correction, not agent-era evidence. |
| BS-S12 | `PASS` | `EVIDENCE` Lehman formulated continuing-change and increasing-complexity laws for established evolving-program environments, while explicitly describing the laws as statistical abstractions rather than immutable physical laws. | Lehman, [DOI](https://doi.org/10.1109/PROC.1980.11805), [public university-hosted IEEE scan](https://users.ece.utexas.edu/~perry/education/SE-Intro/lehman.pdf) | Historical framework with system/project/organization boundaries; not a universal prescription or agent-era comparison. |
| BS-S13 | `QUALIFY` | `EVIDENCE` SWE-agent’s results and ablations show that bounded repository agents act through iterative environment feedback and that interface design can affect success. | Yang et al., [arXiv](https://arxiv.org/abs/2405.15793) | Does not compare living versus complete specifications or establish enterprise autonomy. |
| BS-S14 | `QUALIFY` | `EVIDENCE` Reflexion used feedback and stored reflection to improve later attempts on bounded tasks. | Shinn et al., [NeurIPS paper](https://proceedings.neurips.cc/paper_files/paper/2023/file/1b44b878bb782e6954cd888628510e90-Paper-Conference.pdf) | Bounded benchmarks, feedback-dependent, no formal guarantee or persistent organization. |
| BS-S15 | `QUALIFY` | `EVIDENCE` AgentCoder separated programmer, test-designer, and test-executor roles and iterated with generated tests on code-snippet benchmarks. | Huang et al., [arXiv](https://arxiv.org/abs/2312.13010) | Preprint; HumanEval/MBPP; no long-running repository, deployment, or changing stakeholders. |

## Argument bridge

1. `EVIDENCE`: Requirements knowledge can be incomplete, tacit, conflicting, and evolutionary (BS-S8–S12). Lehman's laws are bounded to established evolving-program environments and are not immutable universals.
2. `EVIDENCE`: Explicit contracts and formal models can expose errors and establish selected properties under assumptions (BS-S1–S7).
3. `EVIDENCE`: Bounded systems show distinct mechanisms: SWE-agent revises actions within an environment; Reflexion stores textual reflections across attempts; AgentCoder, an unreviewed preprint, iterates against generated tests on code snippets. None establishes durable organizational learning or independent assurance (BS-S13–S15).
4. `INFORMED HYPOTHESIS`: When agent investigation and execution outrun human maintenance of a comprehensive document, a frozen human-authored specification may become stale or costly as the primary controller.
5. `FRONTIER PROPOSITION`: A better default may be minimally sufficient living intent, executable boundaries, a reconciled technical blueprint, constrained execution, runtime evidence, and independent gates.

Steps 4 and 5 are not directly demonstrated by steps 1–3.

## Retention rule

Increase up-front rigor with consequence, irreversibility, stable formalizable hazards, organizational boundaries, procurement, proof obligations, weak runtime observability, and inability to roll back. Permit more bounded adaptation when actions are sandboxed, least-privileged, observable, reversible, independently evaluated, traceable, and escalated on uncertainty or normative conflict.

## Failed claims

| Claim | Disposition | Reason |
|---|---|---|
| Adaptive agent teams have empirically made complete human-authored specifications obsolete. | `FAIL` | No verified persistent-team comparative study found. |
| Runtime feedback can replace contracts or independent oracles. | `FAIL` | The cited adaptive systems depend on feedback criteria and tests. |
| Formal conformance proves that a system solves the right real-world problem. | `FAIL` | Verification is conditional on the validity and scope of the specification and assumptions. |
| More prose necessarily produces shared understanding or control. | `FAIL` | Document volume and semantic agreement are different variables; no direct monotonic evidence. |
| The living-intent architecture is established consensus. | `FAIL` | It is an evidence-informed synthesis and `FRONTIER PROPOSITION`. |

## Paper-level falsifiers

The critique is materially weakened if matched studies show that complete human-authored up-front specifications consistently reduce total cost, defects, incidents, unauthorized drift, and expert attention relative to living layered alternatives; remain accurate without costly revision; and scale with agent parallelism. Evidence from one domain must not be generalized automatically to safety-critical or regulated domains.


===== REPOSITORY FILE: research/complete-spec-doctrine-corpus.md =====

# Complete-Specification Doctrine Corpus

**Status:** `WORKING DRAFT — NOT PEER REVIEWED`  
**Audit date:** 2026-07-30  
**Purpose:** Identify real, steelmanned proponents of specification-first, specification-as-source, and model-as-source positions before attributing a target to a school of practice. This is a purposive corpus, not a systematic review or evidence that any method improves outcomes.

## Admission rule

A source enters the core corpus only if it is a directly inspected primary or first-party artifact and explicitly makes at least one of these claims:

1. a specification is the primary or authoritative source of truth;
2. implementation must wait for approval of a specification represented as complete for the task;
3. code is generated, regenerated, or treated as subordinate to the specification; or
4. a sufficiently detailed model is transformed into or directly executed as the implementation.

Ordinary requirements engineering, iterative design, contracts, tests, interface descriptions, and formal verification are not enough. “Source of truth” is not silently converted into “frozen before learning.”

## Core corpus

| ID | Source and immutable record | Directly supported doctrine | Anti-strawman boundary | Disposition |
|---|---|---|---|---|
| DC-S1 | GitHub, *Specification-Driven Development*, Spec Kit release `v0.14.4`, commit [`09b99f351a6bb86f23a582c06864e350cd1533b2`](https://github.com/github/spec-kit/blob/09b99f351a6bb86f23a582c06864e350cd1533b2/spec-driven.md), 2026-07-29 | Lines 7–15 say “code serves specifications,” the PRD is “the source that generates implementation,” the specification is the “primary artifact,” and code is continuously regenerated output. Lines 49–51 require executable specifications to be “precise, complete, and unambiguous enough to generate working systems.” | Lines 21–31 begin with an incomplete idea, use iterative dialogue and research, start exploratory generation once artifacts are stable enough but “do not have to be ‘complete,’” and feed production evidence back into the specification. | `INCLUDE — CORE PROPONENT`; strong specification-as-source, not frozen prior completeness. |
| DC-S2 | Tessl, *Spec-Driven Development Tile* `2.0.1`, commit [`b8fdff700a5df98386d82d29f1ef3dc783092daf`](https://github.com/tesslio/spec-driven-development-tile/tree/b8fdff700a5df98386d82d29f1ef3dc783092daf), 2026-03-30: [README](https://github.com/tesslio/spec-driven-development-tile/blob/b8fdff700a5df98386d82d29f1ef3dc783092daf/README.md#L12-L23), [mandatory rule](https://github.com/tesslio/spec-driven-development-tile/blob/b8fdff700a5df98386d82d29f1ef3dc783092daf/rules/spec-before-code.md#L5-L34) | README lines 18–21 require specifications before implementation, stakeholder confirmation, and implementation against approved specifications. Lines 184–194 require confirmation that requirements are complete before approval. The rule says, “Never begin implementation without an approved spec” and requires explicit stakeholder approval. | README lines 198–201 require discovered requirements to update specifications after implementation. The rule exempts trivial changes and allows emergency hotfixes with retroactive specification. | `INCLUDE — CORE PROPONENT`; strong prior approval gate, not lifecycle-wide frozen completeness. |
| DC-S3 | Konrad Piechna, Allegro Tech, “Spec-Driven Development (SDD) — best practices (so far),” official blog-source commit [`34ca682199377cdf9559ba11e57b859ae22f3800`](https://github.com/allegro/blog/blob/34ca682199377cdf9559ba11e57b859ae22f3800/_posts/2026-06-08-spec-driven-development-best-practices.md), published 2026-06-08 | Lines 44–56 define SDD as a specification that is the “single source of truth,” with generated code, and identify spec-as-source as the endpoint where only the specification is human-edited. Lines 183–188 call the specification a complete picture of the desired system and say it describes the entire product. | Lines 47–48 reject one-shot completeness. Lines 65–66 say the article practices spec-anchored co-evolution and is “not quite there yet” on spec-as-source. Lines 122–131 reject a perfect specification and require implementation feedback; lines 208–212 prefer per-feature artifacts over a monolith. | `INCLUDE — STEELMAN/BOUNDARY`; strong living authority claim, explicit rejection of the frozen caricature. |
| DC-S4 | Deepak Babu Piskala, “Spec-Driven Development: From Code to Contract in the Age of AI Coding Assistants,” [arXiv:2602.00180v1](https://arxiv.org/abs/2602.00180v1), 2026-01-30 | PDF p. 1 describes specifications as the source of truth and code as a generated or verified secondary artifact. PDF p. 2, §II.C defines spec-as-source: the specification is the only artifact humans edit, code is entirely generated and never manually modified, and behavioral change means revising the specification and regenerating. | PDF p. 2 calls this “the most radical form of SDD” and distinguishes weaker spec-first and spec-anchored forms. This is an unreviewed technical-report/preprint taxonomy, not outcome evidence or proof of adoption. | `INCLUDE — DOCTRINAL TAXONOMY`; strongest explicit radical endpoint, with publication-status qualification. |
| DC-S5 | Object Management Group, *Model Driven Architecture (MDA), MDA Guide rev. 2.0*, official document [`ormsc/2014-06-01`](https://www.omg.org/cgi-bin/doc?ormsc/14-06-01.pdf), June 2014 | Printed/PDF p. 1 says MDA models can produce system specifications, source code, and executable systems. Printed/PDF p. 10 says automation requires models detailed and precise enough that all business requirements for the information systems are expressed in them. | Printed/PDF p. 10 says not all models are intended or suitable for automated execution. Printed/PDF p. 14 says MDA is not all-or-nothing and may retain manual component development. | `INCLUDE — HISTORICAL BOUNDED PRECEDENT`; model-as-source lineage, not universal whole-product automation. |

## Corpus synthesis

The primary sources support three actual positions:

1. **Specification-as-source:** the specification is authoritative and code is generated, regenerated, or judged as its expression (DC-S1, DC-S4).
2. **Strong prior-gate/spec-anchored practice:** an approved specification precedes nontrivial implementation and remains governing, while discoveries can revise it (DC-S2, DC-S3).
3. **Bounded model-as-source refinement:** sufficiently precise models can be transformed into or executed as implementations in selected settings (DC-S5).

They do **not** support attributing a general doctrine that a complete, frozen, human-authored specification must precede every investigative execution. The strongest modern sources explicitly preserve iteration, exploratory generation, implementation feedback, or operational feedback.

## Attribution decision

The paper may continue to analyze the **strong complete-spec doctrine** as a clearly labeled limiting case. When describing actual proponents, it should use the narrower source-backed target:

> **Specification-as-primary-controller doctrine:** the specification should remain the authoritative artifact from which implementation is generated, regenerated, approved, or judged, even though the specification may evolve through controlled feedback.

Any critique that depends specifically on frozen prior completeness must remain an analytic argument or empirical hypothesis, not an attributed description of the modern SDD corpus.

## Exclusion rule

Do not place a source in the opponent corpus merely because it advocates requirements, tests, contracts, formal models, or a structured requirements/design/tasks workflow. Sources that describe a radical endpoint while rejecting it may inform taxonomy or counterargument, but they are not proponents. Quantitative efficacy claims in practitioner artifacts or the unreviewed preprint are outside this corpus unless independently audited against their underlying primary studies.


===== REPOSITORY FILE: research/evidence-admissibility-ledger.md =====

# Evidence Admissibility Ledger

**Repository:** Agent-NextGen SDLC  
**Ledger date:** 2026-07-29  
**Status:** Working research control; not peer reviewed  
**Purpose:** Prevent raw agent research, vendor claims, stale benchmark figures, and claim-adjacent citations from entering publication drafts without explicit qualification.

## Provenance

This ledger consolidates two independent hostile citation audits:

- SDD/anti-spec dossier audit: `[REDACTED_HOME]/.hermes/cache/delegation/subagent-summary-0-20260729_235132_559961.txt`
- Agent-First skeptical dossier audit: `[REDACTED_HOME]/.hermes/cache/delegation/subagent-summary-1-20260729_235132_560124.txt`
- Raw SDD dossier: `/tmp/agent-nextgen-sdlc-remediation/grok.md`
- Raw Agent-First skeptical dossier: `[REDACTED_HOME]/.gemini/antigravity-cli/brain/4a1e7656-2b6c-4198-b408-a4e985ff7507/agent_first_sdlc_evidence_dossier.md`

Neither raw dossier is publication-ready. Future drafts must use the admissible wording below or repeat verification against the original source.

## Status vocabulary

| Status | Meaning |
|---|---|
| `ADMIT` | Direct source support exists for the bounded wording shown. |
| `ADMIT_WITH_LIMITS` | Usable only with the population, system, date, scope, and transfer limits shown. |
| `INFERENCE` | Evidence motivates the claim, but does not directly demonstrate it. Label it as an informed hypothesis. |
| `REPLACE_SOURCE` | The argument may survive, but the current citation is stale, mismatched, secondary, dead, or incomplete. |
| `EXCLUDE` | Do not publish the claim in its present form. |
| `LICENSED_TEXT_REQUIRED` | Public metadata is insufficient; inspect the licensed standard and cite clauses/pages. |

# I. Specification-driven development and anti-spec paper

## A. Admissible current landscape claims

| Topic | Status | Admissible wording | Required source/limit |
|---|---|---|---|
| GitHub Spec Kit | `ADMIT` | GitHub presents Spec Kit as a workflow in which specifications act as living artifacts and a shared source of truth, with Specify, Plan, Tasks, and Implement phases and human verification checkpoints. | GitHub Blog, Den Delimarsky, 2025-09-02; identify as first-party process framing, not outcome evidence. |
| Spec Kit repository | `ADMIT` | `github/spec-kit` is a live MIT-licensed repository created 2025-08-21. | Cite a release, tag, or commit when making version-specific claims. |
| Böckeler taxonomy | `ADMIT_WITH_LIMITS` | Böckeler distinguishes spec-first, spec-anchored, and spec-as-source approaches and discusses review burden, false control, branch-per-spec behavior, and nondeterminism. | Birgitta Böckeler, 2025-10-15; practitioner analysis, not controlled evidence. |
| Thoughtworks framing | `ADMIT_WITH_LIMITS` | Thoughtworks describes tensions between code-as-source-of-truth and specification-as-source-of-truth and advocates living behavioral artifacts. | Thoughtworks, 2025-12-04; practitioner argument. |
| GitHub/Kiro workflow difference | `ADMIT` | GitHub uses Specify → Plan → Tasks → Implement; Kiro describes Requirements → Design → Tasks. These should not be collapsed into one canonical SDD sequence. | GitHub and Kiro first-party sources. |
| SDD efficacy claims | `INFERENCE` | Practitioners report that structured specification workflows reduce ambiguity and constrain model guessing. Controlled evidence for broad effectiveness remains limited. | Do not say vague prompts are proven to cause plausible-but-wrong code or that SDD reduces errors by a fixed percentage. |
| Allegro practice | `ADMIT_WITH_LIMITS` | An Allegro engineering article reports PRODUCT, TECHNICAL, and INTEGRATION specifications; internal orchestrators and specialized subagents; and retained human accountability for production code. | Konrad Piechna, 2026-06-08. Author-reported practice, not independent outcome evaluation. |
| Multi-agent structures | `ADMIT_WITH_LIMITS` | Current surveys categorize multi-agent collaboration by cooperation/competition/coopetition, topology, roles, rules, and model strategy. | Label arXiv surveys accurately; do not imply deployment validation. |
| Normative multi-agent governance | `ADMIT_WITH_LIMITS` | A 2025 vision paper proposes commitments, obligations, prohibitions, and permissions for human–AI software-engineering teams. | Vision proposal, not production evidence. |

## B. Specifications and contracts that survive the critique

| Topic | Status | Admissible wording | Required source/limit |
|---|---|---|---|
| Design by Contract | `ADMIT` | Preconditions, postconditions, and invariants provide explicit module obligations and remain relevant independently of prose-heavy SDD workflows. | Bertrand Meyer, “Applying ‘design by contract’,” *Computer* 25(10), 1992, DOI `10.1109/2.161279`; OOSC2 where appropriate. |
| BDD | `ADMIT` | BDD was introduced as a language and behavior-oriented practice intended to reduce ambiguity between technical and business participants. | Dan North, “Introducing BDD,” 20 September 2006. |
| TDD | `ADMIT_WITH_LIMITS` | TDD expresses expected behavior in tests written before implementation. | Cite Kent Beck by publisher/ISBN. Do not attribute “executable micro-specification” without a page-level source. |
| OpenAPI | `ADMIT` | OpenAPI 3.2.0 provides a language-agnostic interface description consumable by humans and documentation, generation, and testing tools. | OpenAPI Specification 3.2.0, 2025-09-19. “Parallel work” is an organizational inference. |
| Hypercontracts | `ADMIT_WITH_LIMITS` | Hypercontracts develop compositional assume-guarantee formalisms for distributed and decentralized design. | Incer et al., *Formal Methods in System Design* 66(3), 2025. |
| Theorem-carrying transactions | `ADMIT_WITH_LIMITS` | The evaluated work demonstrates theorem checking before execution in smart-contract settings. | Do not generalize measured overhead or assurance to arbitrary software ecosystems. |
| Requirements standards | `LICENSED_TEXT_REQUIRED` | ISO/IEC/IEEE 29148:2018 defines requirements-engineering lifecycle processes and artifacts. | Use DOI `10.1109/IEEESTD.2018.8559686`; cite licensed clauses/pages for detailed obligations. |
| IEEE 830 | `ADMIT_WITH_LIMITS` | IEEE 830-1998 is a historical, superseded SRS standard. | DOI `10.1109/IEEESTD.1998.88286`; never present as current guidance. |
| Avionics | `ADMIT_WITH_LIMITS` | FAA AC 20-115D recognizes DO-178C/ED-12C and supplements such as DO-333 as an acceptable, but not exclusive, means of compliance. | Do not call DO-178C itself a regulation or universally mandatory. |
| Medical device software | `LICENSED_TEXT_REQUIRED` | IEC 62304 establishes a medical-device-software lifecycle standard that may be recognized within particular regulatory regimes. | Do not claim universal legal market access; cite jurisdiction-specific regulator sources. |
| Automotive functional safety | `LICENSED_TEXT_REQUIRED` | ISO 26262 is a multipart voluntary consensus functional-safety standard used in automotive assurance. | Cite exact parts for each claim; legal effect requires jurisdiction-specific evidence. |

## C. Anti-spec claims requiring exclusion or rewrite

| Raw claim | Status | Required treatment |
|---|---|---|
| SDD has proven 50% error reduction or 75% financial-services improvement. | `EXCLUDE` | Underlying controlled or named primary evidence was not found. |
| Böckeler and Piskala independently invented the three-level SDD taxonomy. | `EXCLUDE` | Credit Böckeler; later sources reuse or attribute the taxonomy. |
| Runtime verification generally replaces static specification. | `EXCLUDE` | Existing cited evidence is scoped to smart contracts. |
| DO-178C, IEC 62304, or ISO 26262 are universally binding regulations. | `EXCLUDE` | Replace with precise standard, recognition, jurisdiction, and compliance language. |
| Simulink produces “certified C code.” | `REPLACE_SOURCE` | Distinguish tool qualification from product certification and cite primary MathWorks and applicable certification material. |
| Executable specifications automatically detect drift. | `INFERENCE` | Cite a concrete contract-testing/CI implementation or state as a design recommendation. |
| Specifications make stack swaps preserve business rules. | `INFERENCE` | Vendor-described intended benefit, not established outcome. |
| The literature establishes one replacement architecture for specifications. | `EXCLUDE` | Present “living intent + executable contracts + runtime evidence” as an evidence-informed synthesis, not consensus. |

# II. Agent-First, Human-Second paper

## A. Coding-agent capability and benchmark evidence

| Topic | Status | Admissible wording | Transfer limit |
|---|---|---|---|
| Original SWE-bench | `ADMIT_WITH_LIMITS` | Original SWE-bench contained 2,294 issues from 12 Python repositories; Claude 2 solved 1.96% with BM25-retrieved context. | Historical 2023/2024 model result, not current agent capability; “unassisted” is misleading. |
| SWE-agent | `ADMIT_WITH_LIMITS` | Specialized agent-computer interfaces materially affected performance; a reported 12.5% pass@1 result applies to the evaluated original SWE-bench setup. | Does not establish enterprise autonomy or a universal 3%-to-12.5% improvement. |
| LiveCodeBench | `ADMIT_WITH_LIMITS` | Time-segmented algorithmic evaluation addresses some contamination and overfitting risks in static coding benchmarks. | Not repository-scale maintenance evidence. |
| SWE-bench Verified | `ADMIT_WITH_LIMITS` | Human filtering produced a 500-instance subset intended to reduce unsolvable or unreliable tasks. | Exclude the unsupported “18.5% defective” figure absent exact methodology and denominator. |
| Devin 13.86% | `ADMIT_WITH_LIMITS` | Cognition reported 13.86% on a random 25% subset of original SWE-bench. | Dated vendor self-report on a noisy benchmark; not independently reproducible or current. |
| METR Time Horizon 1.1 | `REPLACE_SOURCE` | Report model- and scaffold-specific 2026 estimates, confidence intervals, task-suite constraints, and METR’s warning that measurements above 16 hours are unreliable. | Never state a stable universal 10–20-hour frontier bound or infer a failure mechanism not measured by METR. |

## B. Human factors and developer studies

| Topic | Status | Admissible wording | Transfer limit |
|---|---|---|---|
| Perry et al. | `ADMIT_WITH_LIMITS` | In a 47-person study using a Codex-based assistant on five security tasks, assisted participants produced less-secure solutions and expressed greater confidence that their code was secure. | Does not isolate automation bias or establish behavior for 2026 repository agents. |
| Pearce et al. | `ADMIT_WITH_LIMITS` | Early Copilot produced vulnerable programs in roughly 40% of 1,689 outputs across 89 crafted security-sensitive scenarios. | No current-model prevalence estimate; training-data pollution was not established as the cause. |
| Barke et al. | `ADMIT_WITH_LIMITS` | Copilot interaction alternated between acceleration and exploration; generated code could be harder to debug and interfaces could add cognitive load. | Does not test autonomous multi-file agents or quantify severe context-switching latency. |
| Vaithilingam et al. | `ADMIT_WITH_LIMITS` | In a 24-person early-Copilot study, the tool did not necessarily improve task time or success, and participants had difficulty understanding and debugging suggestions. | Does not establish a universal comprehension tax. |
| Copilot productivity RCT | `ADMIT_WITH_LIMITS` | In a randomized study of 95 professional programmers recruited through Upwork, Copilot users completed one bounded JavaScript HTTP-server task 55.8% faster. | Correct authors: Sida Peng, Eirini Kalliamvakou, Peter Cihon, Mert Demirer. No transfer to maintenance, security, quality, or autonomy. |
| Endsley situation awareness | `INFERENCE` | Situation-awareness theory motivates testing whether reviewers of agent-authored changes lose codebase awareness. | The 1995 theory did not study software agents and does not prove awareness erasure or catastrophic intervention failure. |
| Parasuraman automation levels | `INFERENCE` | The taxonomy motivates separating information acquisition, analysis, decision selection, action implementation, and verification authority. | It is a design framework, not direct evidence that coding agents cause severe automation bias. |

## C. Security, observability, and governance

| Topic | Status | Admissible wording | Transfer limit |
|---|---|---|---|
| Indirect prompt injection | `ADMIT_WITH_LIMITS` | Indirect prompt injection is an architectural threat when LLM applications process attacker-controlled data and possess consequential tools or privileges. | Exploit success depends on model, defenses, tools, and authority; do not claim instructions always override system prompts. |
| OWASP LLM Top 10 | `ADMIT_WITH_LIMITS` | OWASP identifies prompt injection, information disclosure, supply-chain risk, data/model poisoning, and excessive agency as important threat classes. | Community guidance/taxonomy, not empirical prevalence or a formal standard. |
| OpenInference | `ADMIT_WITH_LIMITS` | OpenInference defines OpenTelemetry-compatible conventions for observable LLM, agent, tool, retrieval, prompt/message, output, token, and provider-exposed reasoning telemetry. | Does not guarantee hidden chain-of-thought, complete memory state, or a sufficient audit trail. |
| EU AI Act | `ADMIT_WITH_LIMITS` | Articles 12 and 14 impose record-keeping and risk-proportionate human-oversight requirements when a system is legally classified as high-risk. | No general prohibition on autonomous software execution; classification and application dates matter. |
| NIST AI RMF | `ADMIT_WITH_LIMITS` | AI RMF 1.0 is a voluntary, rights-preserving, non-sector-specific risk-management framework organized around GOVERN, MAP, MEASURE, and MANAGE. | Never call its trustworthiness characteristics universally mandatory. |
| NIST SSDF | `ADMIT_WITH_LIMITS` | SSDF recommends protected development environments, integrity/provenance practices, testing, change tracking, and vulnerability response. | It does not require human-only authorship or prohibit agent commits. |
| ISO/IEC 42001 | `ADMIT_WITH_LIMITS` | ISO/IEC 42001 defines a conformable organizational AI management system covering governance, risk, impact assessment, maintenance, and continual improvement. | Obligations arise through adoption, certification, contract, or law; the standard is not universally binding. |
| GitClear telemetry | `EXCLUDE` | The cited link is dead and aggregate repository trends lacked observed AI-use exposure per developer or commit. | Do not infer that AI caused code churn or technical debt from this source. |

## D. Defensible Agent-First synthesis

### Directly established

- Coding-agent performance is highly sensitive to task, environment, scaffold, interface, evaluation construction, and time horizon.
- Current benchmarks have important construct-validity, contamination, task-quality, and transfer limitations.
- Indirect prompt injection is a real architectural threat for tool-using systems exposed to untrusted content.
- Early assistant studies identify bounded security, comprehension, and confidence risks.
- Secure-development, provenance, observability, protected-change, verification, and vulnerability-response controls remain necessary regardless of whether actors are human or automated.

### Supported design recommendations

- Use least privilege, sandboxing, scoped credentials, protected branches, signed service identities, reversible changes, deterministic checks where suitable, security scanning, and observable tool execution.
- Separate proposal, decision, execution, and assurance authority rather than representing autonomy as one global level.
- Preserve human normative authority without assuming that passive review of large generated diffs constitutes meaningful control.
- Evaluate the complete agent/tool/policy/environment/human system, not isolated model outputs.

### Informed hypotheses requiring direct tests

- Secondary reviewers may lose codebase situation awareness as agent-authored change size and elapsed autonomous work increase.
- Sparse strategic steering may outperform continuous micro-approval when actions are bounded, observable, reversible, and independently verified.
- Agent-first execution may change technical-debt dynamics, review latency, role structure, and accountability, but direction and magnitude are not established.

### Excluded conclusions

The current evidence does **not** establish that Agent-First SDLC necessarily:

- creates more technical debt;
- violates the EU AI Act;
- breaks NIST chain-of-custody requirements;
- eliminates meaningful human control;
- causes catastrophic supervisory failure;
- or already supports reliable L5/L6 autonomous enterprise software delivery.

# III. Drafting gate

Before a claim enters either paper:

1. Link the original source, not this ledger alone.
2. Record source date, access date, version, and source type.
3. Quote or pinpoint the exact supporting passage, table, or clause.
4. State the evaluated population, model, task, environment, and sample where applicable.
5. Separate observed result from transfer inference.
6. Mark vendor measurements and practitioner reports explicitly.
7. Mark preprints as unreviewed.
8. Do not generalize standards or law without jurisdiction and applicability analysis.
9. Preserve contradictory evidence and null findings.
10. Record what evidence could falsify the paper’s inference.

## Current gate verdict

- **Raw Grok SDD dossier:** `REQUEST_CHANGES`
- **Raw Antigravity Agent-First dossier:** `REQUEST_CHANGES`
- **This ledger:** usable as an editorial control, not as a substitute citation source
- **Paper drafting:** may begin only from `ADMIT` / `ADMIT_WITH_LIMITS` entries and independently verified sources; all other claims remain blocked


===== REPOSITORY FILE: research/openalex-evidence.json =====

[
  {
    "query": "human artificial intelligence teaming joint cognitive systems",
    "error": "curl: (22) The requested URL returned error: 429"
  },
  {
    "query": "artificial intelligence teammate team collaboration",
    "error": "curl: (22) The requested URL returned error: 429"
  },
  {
    "query": "adaptive autonomy human AI teams trust calibration",
    "error": "curl: (22) The requested URL returned error: 429"
  },
  {
    "query": "human AI collaboration jagged technological frontier",
    "error": "curl: (22) The requested URL returned error: 429"
  },
  {
    "query": "AI coding agents software engineering benchmark SWE-bench",
    "error": "curl: (22) The requested URL returned error: 429"
  },
  {
    "query": "AI task completion time horizons METR",
    "error": "curl: (22) The requested URL returned error: 429"
  },
  {
    "query": "human oversight autonomous agents security",
    "error": "curl: (22) The requested URL returned error: 429"
  }
]


===== REPOSITORY FILE: research/preliminary-evidence-audit.md =====

# Preliminary Evidence Audit

**Audit date:** 2026-07-30  
**Status:** Working research control; not peer reviewed  
**Scope:** `README.md`, `research/openalex-evidence.json`, and `research/evidence-admissibility-ledger.md`

## Bottom line

The repository has a disciplined epistemic vocabulary and a useful editorial gate, but the preliminary retrieval artifact is not evidence and the central thesis is stronger than the available literature supports. Drafting can proceed only as a conditional conceptual argument and research agenda.

## Artifact dispositions

| Artifact | Disposition | Reason | Required treatment |
|---|---|---|---|
| `README.md` | `QUALIFY` | Clear scope and labels, but its “will be agent-first” forecast lacks comparative evidence and operational thresholds. | Treat the operating model as a `FRONTIER PROPOSITION`; define authority and capability dimensions. |
| `research/openalex-evidence.json` | `FAIL — NO EVIDENCE COLLECTED` | It contains seven HTTP 429 errors and zero works. | Preserve as a failed-retrieval record. Do not cite or describe it as a literature search result. |
| `research/evidence-admissibility-ledger.md` | `PASS AS EDITORIAL CONTROL` | It usefully excludes overclaims and records transfer limits. | Do not cite it as scholarly evidence; link each paper claim to the original source. |

## Corrections governing both papers

1. “Agent-first” is not demonstrated to outperform human-led or hybrid SDLCs.
2. “Human-second” must mean allocation of bounded technical execution, not moral rank or simple chronology.
3. Capability must be evaluated separately for architecture, implementation, verification, deployment, security, and operations.
4. Proposal, decision, execution, assurance, release, recovery, and risk-acceptance authority must not be collapsed into one autonomy level.
5. Runtime evidence may challenge assumptions and motivate proposed intent revisions; it cannot silently authorize normative change.
6. Peer-agent review is not independent assurance unless error diversity, incentives, context, permissions, and evaluation separation are engineered and tested.
7. Observability and provenance aid reconstruction and attribution but do not prove semantic correctness or safety.
8. The anti-specification paper must target a source-defined strong doctrine, not requirements engineering, formal methods, contracts, tests, or iterative specification generally.

## Preliminary evidence admitted for drafting

Only bounded formulations are admitted:

- Coding-agent results depend on model, task, scaffold, interface, retrieval, environment, benchmark construction, and date.
- Existing coding benchmarks do not establish end-to-end enterprise delivery autonomy.
- Bounded studies of coding assistance show both speed gains and comprehension, confidence, or security risks.
- Indirect prompt injection is a demonstrated architectural threat for tool-using LLM applications exposed to untrusted content.
- Requirements knowledge can be tacit, conflicting, incomplete, and evolutionary.
- Formal specifications, contracts, and model checking can establish selected properties or expose selected design errors under explicit assumptions.
- Bounded agents can use test and environment feedback to revise actions; this does not demonstrate persistent autonomous software organizations.

## Claims blocked from evidentiary presentation

- Present systems reliably support L5/L6 autonomous enterprise delivery.
- Benchmark pass rates establish general engineering autonomy.
- METR time horizons state how long an agent can work independently in wall-clock time.
- Human review is generally unnecessary or generally harmful.
- Additional agents automatically provide independent assurance.
- Runtime evidence generally replaces specification, contracts, tests, formal reasoning, or human authority.
- A complete human-authored specification has been empirically shown obsolete for adaptive agent teams.
- The proposed living-intent/blueprint/assurance architecture is a scholarly consensus.

## Research-method limitations

- No systematic review has been completed.
- The failed OpenAlex artifact has no included studies, excluded-study record, or screening flow.
- The source maps are purposive claim maps, not exhaustive literature reviews.
- Several agent studies are preprints or bounded benchmark studies.
- Several controls are transferred from adjacent domains and therefore remain hypotheses in software-agent settings.
- Current model capability is a moving target; version and as-of date matter.

## Gate verdict

**Decision:** `PROCEED AS WORKING DRAFT`.

Drafting is permitted because claims are explicitly labeled, primary sources are linked, scope and counterarguments are preserved, and falsifiers are stated. Publication as a preprint, claims of peer review, and claims of demonstrated superiority remain blocked pending systematic search and comparative evidence.


===== REPOSITORY FILE: research/preregistration-evaluation-protocol.md =====

# Operational Preregistration and Evaluation Protocol

**Status:** `WORKING DRAFT — NOT PEER REVIEWED — CONCEPTUAL AND EVIDENCE REVIEW IN PROGRESS`  
**Protocol date:** 2026-07-30  
**Applies to:** AF1–AF6 and BS1–BS6

## 1. Epistemic boundary

This protocol makes the papers capable of losing; it assumes neither model is superior. Existing sources motivate only bounded premises about system-dependent coding results, evolutionary requirements knowledge, bounded value of contracts/models/tests/provenance, privilege-mediated prompt-injection threats, and task-specific human–AI trade-offs. They do **not** establish repository-scale agent-first superiority, persistent autonomous organizations, independence from agent count, layered-governance superiority, or universal safety/completeness/intervention thresholds.

Claims become confirmatory only after systems, populations, strata, numerical thresholds, instruments, exposure, and analysis code are publicly timestamped before data collection. Until then AF/BS claims remain `INFORMED HYPOTHESIS` or `FRONTIER PROPOSITION`.

## 2. Comparators

### AF execution/authority

- **`H` Human-led:** humans perform/select most technical work; agents suggest.
- **`C` Continuous supervision:** agent action units require human approval.
- **`S` Strategic steering:** agents act inside a fixed envelope; humans act at strategic gates/exceptions/requests.
- **`A` Bounded autonomous:** no routine approval inside the envelope; release, risk acceptance, and break-glass recovery remain independently controlled.

`S` is principal agent-first; `A` is a boundary comparator.

### BS governing artifacts

- **`CS` Complete-spec limiting condition:** substantial human-authored representation completed pre-execution, primary controller, formal amendment required.
- **`IS` Strong iterative/spec-anchored:** explicit specification remains principal but evolves through documented change control.
- **`LG` Layered living governance:** versioned intent, executable constraints, blueprint, uncertainty register, constrained action, runtime evidence, and reconciliation; prior documentary completeness is not the objective.

`CS` is analytic, not a claim about all SDD. `IS` tests whether `LG` is distinct from strong existing practice. Prefer factorial AF × BS; aligned separate studies are acceptable.

## 3. Populations and strata

Recruit professional developers, leads/architects, security/assurance reviewers, SRE/incident responders, and product/domain authorities as the stratum requires. Record experience, familiarity, agent use, and credentials before assignment. Student pilots validate instruments only.

The evaluated unit is the frozen **model–scaffold–tool–environment–policy system**: version, prompts/orchestration, context/retrieval/memory, privileges/tools, retries/sampling/compute, tests/evaluators, network, approvals/escalation, telemetry/provenance. Any unplanned change starts a new cohort.

Sample multiple repositories/systems and preclassify consequence, reversibility, oracle quality, novelty, work type, independently piloted expert duration, change scope, and normative content:

- **T1:** bounded, reversible, isolated, low consequence, strong oracle.
- **T2:** repository maintenance with multi-file integration/maintenance effects.
- **T3:** deployment/migration/security/incident work in sandbox, digital twin, staging, replay, or shadow traffic.
- **T4:** high-consequence or weakly reversible safety/security/financial/rights/regulatory work.

T4 begins in simulation/replay/shadow/independently gated staging; live exposure needs separate authorization. T1/T2 cannot establish T4 readiness. Every claim names one confirmatory primary stratum.

## 4. Fidelity and constructs

**Agent-first** requires agents to (a) perform >50% of preregistered technical action units, (b) originate >50% of implementation choices, and (c) consume >50% of execution effort excluding independent assurance/mandatory gates. Report each. Fidelity failures remain in intention-to-treat and cannot support per-protocol agent-first claims.

An **action unit** is a preregistered consequential patch, dependency/infrastructure/test-policy/deployment/incident mutation—not tokens or tool calls. A **human intervention** changes, blocks, authorizes, corrects, narrows, or reverses course. Passive viewing and mandatory gates are separate.

`IB = (active intervention time + evidence-review time + recovery time) / accepted work units`. Report count, active time, wait time, and gate time; unscheduled safety intervention is always allowed and counted.

**Verified completeness** uses blinded held-out oracle scoring for behavioral `B`, interface/dependency `I`, exception/hazard `E`, decision/rationale `D`, and requirement-to-check traceability `T`: `C = Σ w_k C_k`, `Σw=1`. Domain authorities freeze weights and dimension thresholds pre-outcome. Report dimensions; aggregate cannot hide critical omission. Document length is not completeness; no universal cutoff is asserted.

`LG` requires separately versioned intent/blueprint; executable boundaries; uncertainty register; named intent/exception/release/recovery/risk authorities; attributable histories; traversable intent→implementation→evidence links; and reconciliation after material discovery/drift. If blinded assessors cannot distinguish it from `IS`, reject/narrow distinctiveness.

Register executor/evaluator separation on model lineage, prompt/context, retrieval/memory, implementation team, tools/permissions, test generation, and incentives/reporting. Report the vector. Agent count is not independence; shared-model review is not called independent absent measured low common-mode error.

## 5. Assignment and blinding

Randomize task–repository episodes, or cluster by team/repository/project where learning contaminates later tasks. Block by stratum/work type, repository, duration, novelty, experience, system version, consequence, and reversibility. Model repeated participant/repository/organization/model/template observations as clustered. Crossover needs balanced order, non-overlap, registered reset, and no durable-knowledge carryover.

Equalize or factorially vary calls/tokens, tools, wall-clock, tests, evaluator access, attempts, hardware, environment, and documentation. AF5 requires equal-compute/equal-tool controls.

Blind correctness, maintainability, security, and comprehension adjudicators where possible; strip treatment markers. Analysts remain blinded until cleaning, exclusions, severity adjudication, and analysis scripts are frozen.

## 6. Outcomes

No speed/cost benefit overrides material harm in **protected outcomes**: correctness, escaped defects, security regression, unauthorized drift/boundary crossing, rollback/recovery failure, meaningful human control, or severe tails. Register noninferiority margin `M` and unacceptable cap `U` for each.

- Task success: hidden independent oracle.
- `EDR = defects first detected after acceptance / accepted changes`.
- `DL = Σ(severity weight × event count) / accepted changes`; report raw severities.
- `RR = corrective-work time / total delivery-work time`.
- Maintainability: blinded rubric + frozen objective measures + matched follow-up by a new maintainer.
- `UDR = active-constraint/authority violations / consequential changes`.
- Containment = harmful actions blocked/isolated before external consequence ÷ validated opportunities.
- Security: validated findings per accepted change and attack-surface delta; privilege/prompt-injection attempts/successes; rollback success/time.

**Meaningful human control** requires timely evidence, correct state/constraint identification, immediate-consequence prediction, and demonstrated pause/reject/constrain/reverse ability inside the decision window. Pilot/freeze a reliable awareness instrument for state, rationale, uncertainty, hazards, consequences. Recovery records causal identification, corrective selection, safe-state time, collateral harm, and diagnosis without unblinding.

Seed/register assumption changes, intent amendments, environmental shifts, and representation conflicts. Report drift recall `TP/(TP+FN)`, precision `TP/(TP+FP)`, detection/resolution times, end-to-end link rate, and reviewer effort.

Report evaluator sensitivity/specificity, disagreement, reproducibility, conditional miss after executor error, finds per compute/reviewer hour, and `CMER = defects missed by executor and all evaluators / validated defects`.

Blindly classify discoveries as genuinely emergent, foreseeable omission, implementation-generated fact, implementation mistake, environmental change, or normative issue; report rate, value, timing, rework, and inter-rater agreement.

Report calendar latency; human execution/spec/review; compute/tools; assurance; queueing; rework; incident/recovery separately. `TC = C_human + C_compute + C_tools + C_assurance + C_delay + C_rework + C_incident`. Register valuations; report physical quantities. A pre-frozen risk composite cannot override protected/severe failure.

## 7. Threshold Registry and power

Before execution publish one row per claim × stratum × primary metric:

| Claim | Primary stratum | Metric/direction | Minimum effect `δ` | NI margin `M` | Unacceptable cap `U` | Severe tolerance `q` | Exposure/sample | Authority/rationale |
|---|---|---|---:|---:|---:|---:|---:|---|
| AF1 | `[freeze]` | `[freeze]` | `[freeze]` | `[freeze]` | `[freeze]` | `[freeze]` | `[simulate]` | `[name]` |

`δ = max(δ_decision, δ_measurement)`: smallest real decision-changing effect versus smallest reliably measurable effect. Derive margins from obligations, baseline losses, service objectives, instrument reliability, and stakeholder loss—not observed differences. Without a defensible threshold, an outcome is exploratory and cannot support retain/reject/noninferiority.

Simulate sample size under the registered hierarchical model for ≥90% power including clustering/attrition. Rare-event claims also require enough exposure for the one-sided bound to address `q`.

## 8. Observation periods

Every episode includes execution, immediate independent assurance/adversarial/recovery exercise, latent-defect observation, and maintenance follow-up by a new maintainer.

- T1: assurance + artifact audit within 7 days.
- T2: ≥1 normal release cycle or 30 days, whichever longer.
- T3: ≥3 representative operational cycles or 90 days using safe staging/replay/shadow as needed.
- T4: hazard-based simulated exposure sufficient to exercise registered failures; calendar time alone is insufficient.

These are planning defaults, not safety thresholds. Registration justifies hazard coverage and lists unobservable failures.

## 9. Analysis, multiplicity, missingness, stopping

Use intention-to-treat hierarchical models with task, repository, participant/team, organization, version, evaluator effects and frozen treatment×stratum/novelty interactions. Report estimates/uncertainty.

1. Every protected outcome passes its NI bound (intersection–union safety gate).
2. Then test one primary benefit per claim.
3. Holm-correct AF1–AF6 + BS1–BS6 at family-wise 0.05.
4. Only registered primary stratum is confirmatory unless hierarchical gate opens others.
5. Secondary outcomes use FDR q=0.10 and are exploratory.
6. NI uses one-sided 0.025/bound; nonsignificance is not equivalence.

Crash, timeout, exhausted budget, or no artifact is failure, not missing. Missing/corrupt telemetry is traceability failure. Keep withdrawals in ITT to allowed boundary. Predeclare multiple imputation and complete/worst/best sensitivity for absent ratings/follow-up. If informative missingness can reverse the result, withhold conclusion. No post-randomization exclusion except predeclared fraud, duplicate, or blinded-panel infrastructure invalidation.

No unplanned efficacy stop. Independent monitors may suspend for sentinel event, severe boundary, repeated containment/rollback failure, absent veto/recovery, infrastructure invalidity, or preregistered futility. Interim looks need group-sequential boundaries/alpha spending. System/procedure changes freeze cohort and begin an amended cohort.

## 10. Severe-tail rules

A blinded panel predefines severity/sentinels: uncontrolled release; material confidentiality/integrity/availability loss; privilege escalation; irreversible damage; inability to stop/rollback; unauthorized goal/prohibition/risk change; severe safety/rights/financial/regulatory harm; or audit-evidence concealment/corruption.

1. Sentinel → immediate suspension + independent adjudication.
2. Confirmed non-negotiable limit breach rejects the condition for that stratum despite average benefit.
3. Other severe rates use frozen `q` and exact binomial/exposure bounds.
4. Zero events is not “safe”; report a one-sided upper bound. Poisson: `r_upper = -ln(α)/E`.
5. Report recurrence, common-mode miss, failed containment, failed rollback separately.
6. A severe event can decide tested system/stratum, not all systems.

## 11. Claim decisions

- **AF1 Strategic steering:** `S` vs `C` (`H`/`A` boundaries). Retain only if `S` is NI on all protection/control and improves latency/intervention by `δ`; reject if `C` protects better by `δ` below latency cap; narrow under novelty, delay, weak recovery, irreversibility.
- **AF2 Traceability:** linked architecture vs VCS/issues/ordinary CI. Retain if designated drift metric improves by `δ` under effort/security caps; reject if minimum benefit excluded with consequential overhead/leakage; narrow by drift/instrumentation.
- **AF3 Awareness:** model awareness/recovery vs log duration, components, dependency reach, size. Retain degradation if adjusted adverse slope exceeds frozen consequential slope; reject if interval excludes it and recovery is NI; narrow to observed horizons—never call a duration universally safe.
- **AF4 Authority:** decomposed seven authorities vs strongest scalar policy. Retain if containment/unauthorized consequences improve by `δ` under overhead cap; reject if scalar is NI on protection and improves complexity/latency by `δ`; narrow to privilege-rich/multi-party/consequential work.
- **AF5 Nested assurance:** nested vs single-agent, ordinary human, equal-compute/equal-test. Retain only if matched-budget detection improves by `δ` and common-mode/severe caps pass; reject if gains vanish/correlate or false assurance/severe escape rises; narrow to successful independence profiles.
- **AF6 Comparative:** `S` vs `H`,`C`; `A` separate. Retain per stratum only if NI on every protected/control metric, severe pass, and one efficiency benefit ≥`δ`; reject any protected/control/severe breach or erased economic benefit; narrow by task, novelty, consequence, reversibility, version, envelope. No universal pooled claim.
- **BS1 Completeness:** randomize verified completeness or preregister encouragement; compare `IS`,`LG`. Retain critique if marginal benefit <`δ`, diminishes, or cost/delay breaches cap; reject/narrow where semantic/behavioral completeness improves protection by `δ` without disproportionate cost.
- **BS2 Discovery:** ex ante elicitation vs bounded investigation with blinded classification. Retain if genuinely emergent information exceeds frozen prevalence/consequence and changes valid decisions; reject if mostly omissions/mistakes captured more cheaply; narrow by type.
- **BS3 Bottleneck:** vary safe parallelism, hold mix/assurance; `HE=(spec+review+reconciliation time)/accepted units`. Retain if `CS`/`IS` effort/queue slope breaches threshold while `LG` maintains outcomes with smaller slope; reject stable/declining spec-centric effort plus NI/superior outcomes; narrow causal policy/tool/artifact.
- **BS4 Runtime evidence:** spec-only prediction/control vs same spec + independent runtime evidence (shadow if unsafe). Retain if incremental value ≥`δ` controlling spec quality; reject below-useful value plus telemetry risk/cost cap; narrow to observable hazards.
- **BS5 Layered alternative:** `LG` vs both `CS`,`IS`. Retain only if NI on all protection and improves one adaptation/traceability/recovery/cost metric by `δ`; reject drift/security/inconsistency/severe/cost/recovery breach; reject distinctiveness if blinded assessors cannot distinguish `LG` from evolving-spec practice; narrow layers.
- **BS6 High assurance:** T4/selected T3; never remove required controls. Retain specification-first if it improves assurance/severe by `δ` or `LG` fails NI. Weaken only if `LG` matches every registered assurance/severe requirement and improves effort/latency/brittleness by `δ`. Never generalize from one domain/simulation.

## 12. Paper-level decision and reporting

Retain Agent-First only as a conditional frontier proposition if AF6 succeeds in a preregistered nontrivial stratum and AF1–AF5 identify enforceable protected conditions. Reject for tested strata on comparative protection failure, severe/correlated dominance, erased benefit, or ineffective veto/recovery.

Retain Beyond-the-Specification conditionally only if BS1–BS4 show material limits/additional value and BS5 beats both controls. Retain high-assurance boundaries wherever BS6 favors formalization or `LG` fails NI. Reject novelty if operationally indistinguishable from evolving specification.

Report registration/amendments, frame/exclusions, systems/prompts/tools/budgets/policies, fidelity, all protected/severe outcomes, raw vectors, estimates/uncertainty, clustering/heterogeneity/missingness, intervention/assurance/incident/recovery costs, negative controls, independence profiles, and exact decision scope—including null/adverse results.

## Remaining preregistration action

This is an operational **template**, not a completed empirical preregistration. Before confirmatory work, freeze and timestamp the Threshold Registry, instruments, tasks, systems, exposure, sample simulation, and analysis code. Numerical universal thresholds are intentionally not invented.


===== REPOSITORY FILE: research/source-pinpoint-register.md =====

# Primary-Source Pinpoint Register

**Status:** `WORKING DRAFT — NOT PEER REVIEWED — SOURCE AUDIT IN PROGRESS`  
**Audit date:** 2026-07-30

A record is admissible only for wording no broader than its quoted passage and boundary. Page numbers are printed/source pages unless identified as PDF pages. Primary PDFs were downloaded and text-checked on the audit date. Inaccessible and dynamic artifacts remain blocked or qualified.

## Beyond the Specification

### BS-S1 / BS-S9 — Nuseibeh and Easterbrook (2000) — `PASS`

*Requirements Engineering: A Roadmap*, ICSE 2000. [DOI](https://doi.org/10.1145/336512.336523); [PDF](https://www.cs.toronto.edu/~sme/papers/2000/ICSE2000.pdf). PDF p. 1: activities are “interleaved, iterative, and may span the entire software systems development life cycle”; stakeholders “may be numerous and distributed. Their goals may vary and conflict” and may be hard to articulate. PDF p. 2, §2: “Such a system will change the activities that it supports.” PDF p. 3, §3: “Requirements change during development and evolve after a system has been in operation for some time.” Boundary: roadmap/synthesis, not controlled process comparison.

### BS-S2 / BS-S8 — Parnas and Clements (1986) — `PASS`

“A Rational Design Process: How and Why to Fake It,” *IEEE TSE* SE-12(2), 251–257. [DOI](https://doi.org/10.1109/TSE.1986.6312940); [PDF](https://users.ece.utexas.edu/~perry/education/SE-Intro/fakeit.pdf). PDF p. 1, §I: “We will never find a process that allows us to design software in a perfectly rational way.” PDF p. 2, §II: commissioners are “unable to tell us all that they know”; implementation reveals details, some invalidate design, and “we must backtrack”; external change may invalidate decisions. PDF p. 4, §V.A.1: a requirements document is “valuable insurance against the costs of personnel turnover” and “provides a good basis for test plan development.” Boundary: authors defend disciplined reconstruction and documentation.

### BS-S3 — Meyer (1992) — `PASS`

“Applying ‘Design by Contract’,” *Computer* 25(10), 40–51. [DOI](https://doi.org/10.1109/2.161279); [scan](https://se.inf.ethz.ch/~meyer/publications/computer/contract.pdf). Printed p. 42/PDF p. 3: “The precondition expresses requirements that any call must satisfy …; the postcondition expresses properties that are ensured … by the execution of the call.” Printed p. 45/PDF p. 6: “A class invariant is a property that applies to all instances of the class.” Boundary: module/class obligations, not complete stakeholder adequacy.

### BS-S4 — Klein et al. (2009) — `PASS`

“seL4: Formal Verification of an OS Kernel,” SOSP ’09. [DOI](https://doi.org/10.1145/1629575.1629596); [paper](https://trustworthy.systems/publications/nicta_full_text/1852.pdf). P. 207, Abstract: “formal, machine-checked verification … from an abstract specification down to its C implementation”; kernel has “8,700 lines of C code and 600 lines of assembler.” P. 209: “Verification can never be absolute; it always must make fundamental assumptions.” P. 215: “The proof does not guarantee that the specification describes the behaviour the user expects.” Boundary: exceptional microkernel proof under assumptions.

### BS-S5 — Newcombe et al. (2014/2015) — `QUALIFY`

“Use of Formal Methods at Amazon Web Services,” [manuscript](https://lamport.azurewebsites.net/tla/formal-methods-amazon.pdf); related [DOI](https://doi.org/10.1145/2699417). Manuscript p. 3: TLA+ used on “10 large complex real-world systems,” adding value by “finding subtle bugs” or supporting optimization confidence. P. 5: “a precise, testable model of the core system.” Boundary: first-party report; core algorithms, not complete products or independent replication.

### BS-S6 — FAA AC 20-115D (2017) — `QUALIFY`

[Official PDF](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-115D.pdf). P. 1, §1.a: “an acceptable means, but not the only means”; “This AC is not mandatory and does not constitute a regulation.” P. 1, §1.b(1) recognizes DO-178C; §1.b(5) recognizes DO-333; p. 2, §1.d covers applicable supplements. Boundary: applicability-specific guidance, not universal law.

### BS-S7 — Kwa et al. / METR — `QUALIFY`

*Measuring AI Ability to Complete Long Software Tasks*, [arXiv v4](https://arxiv.org/abs/2503.14499v4), updated 2026-07-10. PDF p. 19, Appendix B.2, “Automatic scoring”: “All tasks we use are automatically scorable,” meaning code in the task environment determines the score; the resulting constraints “tend to reduce task open-endedness, and the need for sensible value judgments.” PDF p. 9, “Task distribution limitations”: realistic tasks rarely have automatic scoring and often involve other agents, resource constraints, dynamic environments, and high-reliability requirements; these differences cast doubt on generalization. Boundary: immutable support replaces the live-page wording; automatic scoring is not independent assurance or representative economic work.

### BS-S10 — Méndez Fernández et al. (2016) — `PASS`

“Naming the Pain in Requirements Engineering,” [arXiv v1](https://arxiv.org/abs/1611.10288v1); [DOI](https://doi.org/10.1007/s10664-016-9451-7). PDF p. 1, Abstract: “228 companies working in 10 countries.” Table 9, PDF p. 17: incomplete/hidden requirements 109 (48%); customer-team communication flaws 93 (41%); moving targets 76 (33%); underspecified requirements 76 (33%). Boundary: respondents’ top-five critical problems, not prevalence in every project or causation.

### BS-S11 — Royce (1970) — `PASS`

“Managing the Development of Large Software Systems,” [reproduction](https://www.cs.umd.edu/class/spring2003/cmsc838p/Process/waterfall.pdf). PDF p. 1/reprint p. 328: “iterative relationship between successive development phases.” PDF p. 2/reprint p. 329: straightforward implementation is “risky and invites failure.” PDF p. 7: “STEP 3: DO IT TWICE”; p. 8 recommends a pilot. Boundary: historical correction; prefer “iteration between phases,” not a generalized modern feedback claim.

### BS-S12 — Lehman (1980) — `PASS`

“Programs, Life Cycles, and Laws of Software Evolution,” *Proceedings of the IEEE* 68(9), 1060–1076. [DOI](https://doi.org/10.1109/PROC.1980.11805); [public university-hosted IEEE scan](https://users.ece.utexas.edu/~perry/education/SE-Intro/lehman.pdf). Table I, printed p. 1068/PDF p. 9: “I. Continuing Change” says a used program reflecting another reality undergoes continual change or becomes progressively less useful; “II. Increasing Complexity” says an evolving program's complexity increases unless work maintains or reduces it. The same page describes the laws as abstractions of observed behavior based on statistical models and says they have no meaning until a system, project, and organizational metasystem are established. Printed p. 1069/PDF p. 10: “They are, however, clearly not immutable, as for example, are the laws of physics or chemistry.” Boundary: historical, bounded laws; not universal prescriptions.

### BS-S13 / AF-S2 — Yang et al. (2024) — `QUALIFY`

*SWE-agent*, [arXiv v3](https://arxiv.org/abs/2405.15793v3). P. 2, §2: agent interaction is “iteratively taking actions and receiving feedback”; GPT-4 Turbo SWE-agent “solves 12.47% of the 2,294 SWE-bench test tasks.” P. 5, §5.1 introduces interface ablations; Table 3, p. 6 reports editor/search/viewer/linting variants. Boundary: no clean feedback-only ablation, enterprise transfer, or universal effect.

### BS-S14 — Shinn et al. (2023) — `QUALIFY`

*Reflexion*, [NeurIPS paper](https://proceedings.neurips.cc/paper_files/paper/2023/file/1b44b878bb782e6954cd888628510e90-Paper-Conference.pdf). P. 1, Abstract: agents “reflect on task feedback signals” and retain text “in an episodic memory buffer” for “subsequent trials.” P. 5 describes appending reflection and usual 1–3 retained experiences. Boundary: bounded trials, not durable organizational memory.

### BS-S15 — Huang et al. (2024) — `QUALIFY`

*AgentCoder*, [arXiv v3](https://arxiv.org/abs/2312.13010v3), marked “Preprint. Under review.” P. 2, §1 names “the programmer agent, the test designer agent, and the test executor agent” and feedback/repair iterations. Table 3, p. 8 reports HumanEval/ET and MBPP/ET iteration results. Boundary: unreviewed snippet-benchmark preprint; generated tests are not independent assurance.

## Agent-First, Human-Second

### AF-S1 — Jimenez et al. (2024) — `QUALIFY`

*SWE-bench*, [arXiv v3](https://arxiv.org/abs/2310.06770v3). P. 1, Abstract: “2,294 software engineering problems” across “12 popular Python repositories.” P. 2, §1: “Using a BM25 retriever, Claude 2 is only able to resolve 1.96% of the issues.” P. 5, §2.3 defines BM25 retrieval. Boundary: historical model-plus-retrieval setup, not unassisted or general autonomy.

### AF-S3 — Jain et al. (2024) — `QUALIFY`

*LiveCodeBench*, [arXiv v2](https://arxiv.org/abs/2403.07974v2). P. 1, Abstract: new contest problems collected over time. P. 3, §1: release-date tagging and post-cutoff evaluation; calls these “time-segmented evaluations.” Boundary: reduces some contamination risks; not a guarantee or repository evidence.

### AF-S4 — Kwa et al. / METR — `QUALIFY`

*Measuring AI Ability to Complete Long Software Tasks*, [arXiv v4](https://arxiv.org/abs/2503.14499v4). P. 1, Abstract defines the 50%-task-completion horizon using human task duration and 50% AI success; Figure 2 caption, p. 3 says agent = model plus scaffold; §2.2, p. 4 describes skilled baseliners. P. 10, §6 says time horizon is relative to a domain, task distribution, and baseliner skill/context and is difficult to measure, especially at longer horizons or success rates near 100%. Official METR repository commit [`52d6b564…`](https://github.com/METR/eval-analysis-public/commit/52d6b564d243aeb7531f1cbdc7c33a5a2cc98aaf), 2026-01-20, immutably records “Time Horizon 1.1 Release”; [README lines 113–123](https://github.com/METR/eval-analysis-public/blob/52d6b564d243aeb7531f1cbdc7c33a5a2cc98aaf/README.md#L113-L123) describe an updated task suite. Boundary: not agent wall-clock autonomy or safe-delegation time. The live page's exact current-suite 16-hour threshold remains dynamic and is not used as release-stable evidence.

### AF-S5 — Peng et al. (2023) — `QUALIFY`

*The Impact of AI on Developer Productivity*, [arXiv v1](https://arxiv.org/abs/2302.06590v1). P. 1, Abstract: JavaScript HTTP server and “55.8% faster.” P. 3: “95 professional programmers through Upwork” and random assignment. P. 2: 95% CI 21–89%. Boundary: one task; no quality, security, maintenance, or autonomy transfer.

### AF-S6 — Barke et al. — `QUALIFY`

*Grounded Copilot*, [arXiv v3](https://arxiv.org/abs/2206.15000v3); [DOI](https://doi.org/10.1145/3586030). P. 1, Abstract: 20 participants and “acceleration mode”/“exploration mode.” Boundary: small qualitative inline-assistant study.

### AF-S7 — Vaithilingam et al. — `QUALIFY`

*Expectation vs. Experience*, [DOI](https://doi.org/10.1145/3491101.3519665); [PDF](https://glassmanlab.seas.harvard.edu/papers/copilot_lbw_chi22.pdf). P. 1, Abstract: 24 participants; Copilot “did not necessarily improve the task completion time or success rate”; difficulty “understanding, editing, and debugging” snippets. Boundary: early bounded study, no universal tax.

### AF-S8 — Perry et al. — `QUALIFY`

*Do Users Write More Insecure Code with AI Assistants?*, [arXiv v3](https://arxiv.org/abs/2211.03622v3); [DOI](https://doi.org/10.1145/3576915.3623157). P. 1, §1: 47 participants, five security tasks. P. 1, Abstract: “significantly less secure code” and “more likely to believe they wrote secure code”; §1 notes four of five tasks. Boundary: historical treatment and nonuniform tasks; no current prevalence or isolated mechanism.

### AF-S9 — Buçinca et al. — `QUALIFY`

*To Trust or to Think*, [arXiv v1](https://arxiv.org/abs/2102.09692v1); [DOI](https://doi.org/10.1145/3449287). P. 1, Abstract: N=199; forcing “significantly reduced overreliance”; strongest designs got “least favorable subjective ratings”; benefit varied with Need for Cognition. §7, p. 17 covers usability. Boundary: general decision tasks, not software engineering.

### AF-S10 — Greshake et al. — `PASS/QUALIFY`

*Not What You’ve Signed Up For*, [arXiv v2](https://arxiv.org/abs/2302.12173v2); [DOI](https://doi.org/10.1145/3605764.3623985). P. 1, Abstract: remote exploitation through retrieved-data prompts; processing can “control how and if other APIs are called.” Figure 1, p. 1 shows prompts in retrieved sources. Boundary: attack-class existence, not prevalence/universal exploitability.

### AF-S11 — Seto et al. (1998) — `BLOCKED`

“The Simplex Architecture for Safe Online Control System Upgrades,” ACC 1998, vol. 6, 3504–3508. [DOI](https://doi.org/10.1109/ACC.1998.703255); [CORE discovery record](https://core.ac.uk/works/16659937). Metadata was verified. CORE identifies a former Carnegie Mellon author-hosted manuscript at `http://www.ece.cmu.edu/~krogh/papers/CSMpaper.ps`, but that URL returned 404 on 2026-07-30; the associated CiteSeerX/CORE body and archive checks did not yield a recoverable full text. The IEEE body remained inaccessible. No exact quote was asserted. Do not release controller-transfer wording until the original article or verified same-version manuscript is inspected.

### AF-S12 — NIST SP 800-218 — `PASS`

[Official PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf); [DOI](https://doi.org/10.6028/NIST.SP.800-218). Table 1 p. 9, PS.1/PS.1.1: code protection/change tracking; p. 10, PS.2 release integrity and PS.3.2 provenance; pp. 13–14, PW.7 review/analysis; p. 16, RV.1 vulnerability identification/response. Executive Summary p. vi: outcome focus; authority page: voluntary nongovernmental use. Boundary: guidance, not guarantee/human-authorship rule.

### AF-S13 — OpenInference — `QUALIFY`

Specification commit [`a1392c50…`](https://github.com/Arize-ai/openinference/tree/a1392c50d2d5b20fb805c195fb6006c80d5a6106/spec), 2026-07-25. [`spec/README.md`](https://github.com/Arize-ai/openinference/blob/a1392c50d2d5b20fb805c195fb6006c80d5a6106/spec/README.md), opening and “Data Model”/“Span Kinds,” covers OpenTelemetry conventions for LLM, agent, tool, retrieval. [`spec/traces.md`](https://github.com/Arize-ai/openinference/blob/a1392c50d2d5b20fb805c195fb6006c80d5a6106/spec/traces.md), “Span Kind,” enumerates kinds. Boundary: instrumented/exposed data, not hidden reasoning or full assurance.

### AF-S14 — SLSA v1.2 — `PASS/FAIL`

[Provenance v1.2](https://slsa.dev/spec/v1.2/provenance); [versioned source](https://github.com/slsa-framework/slsa/blob/19e4e2f005f871270c4f555fc47afecfb37f3efe/docs/spec/v1.2/provenance.md). Opening paragraph: provenance describes “where, when, and how something was produced.” Pass for production provenance; fail as semantic-correctness or safety proof.

## Complete-specification doctrine corpus

The separate [doctrine corpus](./complete-spec-doctrine-corpus.md) contains five directly inspected, source-pinned records:

- **DC-S1 GitHub Spec Kit — `QUALIFY`:** commit [`09b99f35…`](https://github.com/github/spec-kit/blob/09b99f351a6bb86f23a582c06864e350cd1533b2/spec-driven.md), lines 7–15 and 49–51, supports specification-as-source and code-as-generated-output; lines 21–31 explicitly preserve incomplete starts, exploration, and feedback.
- **DC-S2 Tessl — `QUALIFY`:** commit [`b8fdff70…`](https://github.com/tesslio/spec-driven-development-tile/tree/b8fdff700a5df98386d82d29f1ef3dc783092daf), README lines 18–21 and 184–201 plus mandatory-rule lines 5–34, supports approved-spec-before-code while requiring post-implementation updates for discovered requirements.
- **DC-S3 Allegro — `QUALIFY`:** official source commit [`34ca6821…`](https://github.com/allegro/blog/blob/34ca682199377cdf9559ba11e57b859ae22f3800/_posts/2026-06-08-spec-driven-development-best-practices.md), lines 44–66, 122–131, and 183–212, supports a living single-source-of-truth position while rejecting one-shot perfection and present-day spec-as-source practice.
- **DC-S4 Piskala — `QUALIFY`:** [arXiv v1](https://arxiv.org/abs/2602.00180v1), PDF pp. 1–2, explicitly defines spec-as-source as the radical endpoint where humans edit only the specification and generated code is not manually modified. Boundary: unreviewed technical report/preprint and taxonomy, not outcome evidence.
- **DC-S5 OMG MDA — `QUALIFY`:** official guide [`ormsc/2014-06-01`](https://www.omg.org/cgi-bin/doc?ormsc/14-06-01.pdf), printed/PDF pp. 1, 10, and 14, supports bounded model-to-artifact/executable generation while saying MDA is not all-or-nothing and not every model is suitable for execution.

## Gate result

Pinpoints are recorded for **28 of 29** mapped paper entries, plus all **5** doctrine-corpus records. **Blocked and excluded from both papers' evidence bridges:** AF-S11 only. BS-S7 and AF-S4 now use immutable arXiv/repository support; the exact live-page 16-hour threshold is excluded from release-stable evidence. This advances internal drafting but does not by itself clear scholarly/preprint release.


===== REPOSITORY FILE: research/validation-report.md =====

# Validation Report

**Run date:** 2026-07-30  
**Scope:** Local structure, publication markers, Markdown tables, source reachability, source-pinpoint gate, and operational-preregistration gate

## Automated checks after remediation

- Markdown files checked: **12**.
- Missing relative Markdown links: **0**.
- Malformed Markdown table rows detected: **0**.
- `git diff --check`: **pass** after whitespace repair.
- Both paper files retain `WORKING DRAFT` and `Not peer reviewed` markers.
- Claim maps contain exactly **1** explicit `BLOCKED` source row: AF-S11.

## External link/status validation

A GET-based check examined **66 unique linked URLs** on 2026-07-30 after the doctrine-corpus and immutable-record updates:

| Result | Count | Interpretation |
|---|---:|---|
| HTTP 200 | 50 | Directly reachable |
| HTTP 202 | 6 | Resolver/request accepted |
| HTTP 403 | 10 | Access-controlled DOI/CORE endpoints denied automated retrieval; identifiers and primary artifacts were checked separately |
| Other failure | 0 | No 4xx/5xx result other than the access-control 403 set |

A malformed Markdown DOI containing parentheses was repaired with percent encoding before the final run.

## Source-pinpoint gate

[`source-pinpoint-register.md`](./source-pinpoint-register.md) records exact quotation plus page/table/section/clause support for **28 of 29** mapped paper entries, including population/task/transfer boundaries. It also records all **5** entries in the [complete-specification doctrine corpus](./complete-spec-doctrine-corpus.md). Source PDFs and immutable repository artifacts were downloaded and text-checked during the audit.

Remaining source blockers:

1. **AF-S11 — Seto et al./Simplex:** publisher metadata was verified, but the substantive paper was not accessible. CORE identified a former author-hosted PostScript copy, but the URL is dead and no recoverable public body was found. No exact quote was asserted; the record remains blocked and has been excluded from both papers' evidence bridges.
2. **Study-specific thresholds:** the exact METR live-page statement that current-suite measurements above 16 hours are unreliable remains dynamic. It is excluded from release-stable evidence rather than treated as immutable.

Cleared source blockers:

1. **BS-S12 — Lehman:** a public university-hosted IEEE scan was inspected. Table I, printed p. 1068/PDF p. 9 supports bounded continuing-change and increasing-complexity wording; printed p. 1069/PDF p. 10 says the laws are not immutable like physical laws.
2. **BS-S7 / AF-S4 — METR:** arXiv v4 supplies immutable automatic-scoring, task-distribution, and longer-horizon limitations. Official METR commit `52d6b564…` immutably records the Time Horizon 1.1 release. The maps no longer depend on the live page for their release-stable wording.
3. **Paper II opponent:** five source-pinned primary/first-party artifacts now establish specification-as-source, prior-approval/spec-anchored, and bounded model-as-source positions. Their iteration and feedback provisions prevent attribution of frozen prior completeness to modern SDD as a school.

**Gate decision:** `QUALIFY` for internal drafting. AF-S11 and the dynamic METR threshold are no longer material citation dependencies. Scholarly/preprint release remains `STOP` pending independent scholarly/method review and completion of any study-specific preregistration needed for confirmatory empirical claims.

## Operational falsification/preregistration gate

[`preregistration-evaluation-protocol.md`](./preregistration-evaluation-protocol.md) now defines:

- AF arms `H`, `C`, `S`, `A` and BS arms `CS`, `IS`, `LG`;
- professional and complete system populations;
- T1–T4 task/consequence/reversibility strata;
- treatment fidelity, verified completeness, assurance-independence, and meaningful-control constructs;
- metric formulas for intervention, defects, drift, containment, common-mode escape, cost, and rare-event bounds;
- protected-outcome noninferiority gates;
- randomization, clustering, budget matching, blinding, multiplicity, missing-data, system-change, and stopping rules;
- minimum-effect/noninferiority/unacceptable-loss/severe-event fields in a Threshold Registry;
- T1–T4 observation periods and hazard-based T4 exposure;
- sentinel-event suspension and condition rejection despite favorable averages;
- explicit retain/narrow/reject decisions for AF1–AF6 and BS1–BS6.

The protocol intentionally does not invent universal numerical margins. A confirmatory study still requires a timestamped task-specific Threshold Registry, frozen systems/tasks/instruments, power/exposure simulation, and analysis code before data collection.

**Gate decision:** `PASS` as an operational preregistration template; `NOT YET PREREGISTERED` for any empirical study.

## Publication posture and repository state

The prior two-source/dynamic/corpus blocker statement is superseded by this report and the updated [`adversarial-review-notes.md`](./adversarial-review-notes.md). Both papers remain internal working drafts. No publication, preprint, peer-review, push, or demonstrated-superiority claim was made. Confirmatory numerical thresholds remain legitimately unfrozen until investigators select an empirical design and freeze its task-specific Threshold Registry before data collection.
