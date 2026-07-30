# Agent-First, Human-Second

**Status:** `WORKING DRAFT — NOT PEER REVIEWED — CONCEPTUAL AND EVIDENCE REVIEW IN PROGRESS`
**Draft date:** 2026-07-30  
**Evidence map:** [`../research/claim-source-map-agent-first.md`](../research/claim-source-map-agent-first.md)  
**Adversarial review:** [`../research/adversarial-review-notes.md`](../research/adversarial-review-notes.md)

**Source pinpoints:** [`../research/source-pinpoint-register.md`](../research/source-pinpoint-register.md)

**Evaluation protocol:** [`../research/preregistration-evaluation-protocol.md`](../research/preregistration-evaluation-protocol.md)

## Abstract

This working paper develops a conditional operating model for software delivery in which AI agents lead bounded technical execution while humans and human institutions retain authority over product intent, contested values, deployment boundaries, exceptions, and acceptance of residual risk. It separates autonomy into proposal, decision, execution, assurance, release, recovery, and risk-acceptance authority rather than assigning a system one global level. The proposed model connects three continuously revised objects: living intent, an inspectable technical blueprint, and runtime assurance evidence. The paper does not claim that present agents reliably operate enterprise software without close supervision. Current evidence instead shows that measured coding performance depends on task construction, interfaces, scaffolds, environments, and evaluation horizons, while bounded human studies and security research identify comprehension, confidence, and tool-use risks. Agent-first delivery is therefore treated as a frontier proposition. A linked operational protocol specifies comparators, populations, metrics, observation periods, severe-tail rules, and decisions; task-specific numerical margins still require a timestamped Threshold Registry before confirmatory data collection.

## 1. Thesis and non-claim

> `FRONTIER PROPOSITION` In delivery settings where agent systems meet preregistered, stratum-specific capability, security, and assurance thresholds, agents may perform most bounded technical execution. Designated human institutions would retain authority over goals, constraints, deployment boundaries, exceptions, and acceptance of residual risk. This paper asks when that arrangement outperforms human-led and other hybrid alternatives.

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

Each claimed assurance path must register an independence profile covering provider/model/training lineage; prompt and context; retrieval and memory; implementation ownership; tools, permissions, and credentials; test/oracle and evidence channels; incentives; and compromise domains. Shared-model or shared-prompt review is dependent checking unless measured otherwise. Independence claims require seeded/adversarial probes of common-mode escape and false assurance, integrity-protected out-of-band evidence where feasible, evaluator rotation or equivalent anti-collusion controls, and fail-closed release when required independence evidence is absent.

## 4. Current empirical boundary

### 4.1 Capability is a systems property

> `EVIDENCE` SWE-agent’s reported performance and ablations support evaluating coding capability as a property of a model–interface–tool–environment system, not a model in isolation ([Yang et al.](https://arxiv.org/abs/2405.15793v3)).

> `EVIDENCE` METR’s time horizon is the human-expert task duration at which an evaluated model-and-scaffold is predicted to succeed at a stated probability; it is not the wall-clock time an agent can safely work alone ([Kwa et al.](https://arxiv.org/abs/2503.14499v4)). The metric is relative to a domain, task distribution, and baseliner skill/context, and the paper reports that it becomes harder to measure at longer horizons. An exact current-suite threshold appears on a changing dashboard and is excluded from release-stable evidence.

These results justify bounded measurement, not claims of enterprise autonomy. Capability should be reported separately for task class, duration, novelty, tool authority, intervention rate, severe-failure rate, recovery, assurance independence, latency, and cost.

### 4.2 Human assistance results are mixed and bounded

> `EVIDENCE` In one randomized experiment, 95 professional programmers with Copilot completed a bounded JavaScript HTTP-server task 55.8% faster than controls ([Peng et al.](https://arxiv.org/abs/2302.06590v1)).

> `EVIDENCE` In a different randomized controlled trial, 16 experienced open-source developers completed 246 tasks in mature repositories with task-level AI availability randomized; early-2025 tools increased measured completion time by 19%, despite participants forecasting speedups ([Becker et al.](https://arxiv.org/abs/2507.09089)). The result is bounded to experienced maintainers, established repositories, and the February–June 2025 tool frontier; it does not establish effects for 2026 autonomous systems, greenfield work, or enterprise-wide productivity.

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
4. run deterministic checks and evaluators under a registered independence profile;
5. escalate uncertainty, conflict, irreversibility, or authority-boundary crossings;
6. stage release and observe outcomes;
7. reconcile evidence with the blueprint and propose intent updates when warranted.

> `FRONTIER PROPOSITION` Nested review can replace some routine human technical review only where assurance independence is demonstrated, common-mode errors are measured, and humans retain effective intervention and recovery powers.

Release gates should measure common-mode escape and false-assurance rates under seeded and adversarial probes, not reviewer agreement alone. Automatic suspension and break-glass recovery must be enforceable outside the executor's identity, credentials, and process tree. A failed independence profile, evidence-integrity failure, or protected common-mode cap is a release failure rather than an invitation to average across other benefits.

Separating capable execution from independently enforced safety envelopes and recovery is a `FRONTIER PROPOSITION`, not evidence. No source-backed Simplex analogy is used: the original substantive text remains inaccessible, and architecture and product decisions may lack a simple safe fallback.

## 8. Human roles and accountability

Humans may serve as sources of situated context, product-intent authorities, adjudicators of contested values, designers of delegation boundaries, exception resolvers, incident governors, and risk acceptors. Yet nominal approval is not meaningful control.

> `INFORMED HYPOTHESIS` Sparse strategic steering will outperform continuous micro-approval only when actions are bounded, observable, reversible, and independently checked.

Responsibility must not collapse onto a nominal approver. It should be allocated among organizations and natural persons according to authority, knowledge, control, and legal duty. Vendors, deployers, executives, control designers, operators, and assurance providers may each bear distinct responsibilities.

The operating model must also account for displaced human labor and governance work: task and environment construction, oracle creation, security adjudication, exception handling, monitoring, repair, benchmark curation, and assurance. Contestability, remedy, incident investigation, privacy, worker and deskilling effects, environmental accounting, and standing for affected publics are decision inputs and protected constraints, not optional externalities.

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
