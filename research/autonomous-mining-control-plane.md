# Autonomous Mining Control Plane

**Status:** `WORKING DRAFT — NOT PEER REVIEWED — CONCEPTUAL AND EVIDENCE REVIEW IN PROGRESS`
**Control date:** 2026-07-31
**Applies to:** both working papers and the operational evaluation protocol

## 1. Purpose and boundary

This control defines the missing discovery layer in the proposed Agent-NextGen SDLC. **Mining** means authorized, provenance-preserving collection and analysis of decision-relevant evidence. It does not mean covert surveillance, unbounded scraping, extraction of private data, or automatic authority to change goals.

The design objective is to make research, discovery, synthesis, technical inspection, evaluation, and feedback processing autonomous by default inside explicit access and consequence boundaries. Humans and human institutions retain authority where a decision is normative, private context is inaccessible, evidence conflicts below a registered confidence threshold, consequences are high or weakly reversible, or residual risk requires an accountable acceptance decision.

> `FRONTIER PROPOSITION` A provenance-bearing mining fabric may reduce routine human specification, research, review, and coordination work while preserving or improving protected outcomes. Existing evidence does not establish this proposition for persistent software-delivery organizations.

## 2. Mining taxonomy

The taxonomy is functional rather than organizational. One collector may serve several miners, and a miner may use several agents, deterministic tools, or human-provided records.

| Miner | Authorized evidence | Collector and refresh trigger | Principal output | Typical failure |
|---|---|---|---|---|
| **Research and precedent mining** | Primary literature, standards, official documentation, source code, prior decisions | Source-retrieval and citation agents; on a new question, source/version change, scheduled horizon recheck, or contradiction | Bounded claims, citations, competing explanations, source gaps | Citation laundering, stale or secondary evidence |
| **Taste and preference mining** | Explicit selections, edits, rejections, style artifacts, authorized interaction history | Comparison/edit event ingestors and preference-model evaluators; on explicit choice, correction, consent change, or model expiry | Versioned preference hypotheses and option-ranking criteria | Covert profiling, overfitting, confusing inferred taste with authority |
| **User, behavior, and context mining** | Consented research, support records, workflow observations, accessibility evidence, field telemetry | Purpose-bound research, support, and telemetry connectors; on approved batch/window, material context change, correction, or consent revocation | User/context models, friction hypotheses, affected-party map | Sampling bias, privacy invasion, proxy discrimination |
| **Problem and opportunity mining** | Repeated workarounds, unmet outcomes, incidents, requests, market and domain evidence | Clustering and outcome-gap agents; scheduled review plus incident, request-volume, or unmet-outcome trigger | Ranked problem hypotheses and bounded opportunities | Optimizing engagement or volume instead of legitimate outcomes |
| **Requirement and constraint mining** | Policies, contracts, issues, architecture records, regulations, explicit intent | Version-aware parsers and contradiction checkers; on policy, contract, issue, architecture, or applicable-obligation change | Candidate requirements, prohibitions, assumptions, unresolved conflicts | Treating extracted text as complete or legally authoritative |
| **Codebase, architecture, and dependency mining** | Repositories, build graphs, interfaces, tests, deployments, dependency records | Static/dynamic analyzers and dependency graphers; every material commit, build, deployment, dependency update, or architecture decision | Current blueprint, invariants, change surfaces, coupling and debt hypotheses | Mistaking static structure for runtime behavior |
| **Risk, security, privacy, and compliance mining** | Threat models, advisories, controls, data flows, access logs, applicable obligations | Scanners, advisory feeds, data-flow analyzers, and obligation checkers; scheduled plus threat, dependency, control, data-flow, or legal change | Hazard register, attack paths, control gaps, escalation requirements | Sensitive-data leakage, false compliance, prompt injection |
| **Evaluation and oracle mining** | Existing tests, incidents, domain invariants, held-out examples, independent assessors | Test/oracle synthesizers and evaluator critics; every material change plus incident, coverage gap, evaluator drift, or new hazard | Candidate oracles, adversarial probes, coverage and independence profiles | Evaluator gaming, circular tests, common-mode failure |
| **Telemetry and outcome mining** | Authorized runtime traces, service objectives, product outcomes, field observations | Least-privilege observability collectors; streaming or approved windows plus anomaly, objective breach, release, and consent/retention change | Drift/anomaly findings and outcome deltas | Goodhart effects, missing context, privacy leakage |
| **Failure and incident mining** | Defects, near misses, rollbacks, postmortems, retries | Incident and defect pipelines; on near miss, escaped defect, rollback, recovery, repeated retry, or postmortem publication | Reusable constraints, regression tests, recovery policies | Blame allocation, survivorship bias, hidden incidents |
| **Feedback, contradiction, and uncertainty mining** | Reviews, disputes, corrections, confidence records, contrary evidence | Evidence-graph critics and correction channels; every synthesis/update plus disagreement, confidence, correction, or contrary-source trigger | Contradiction graph, uncertainty register, targeted questions | Averaging away normative conflict or minority harm |
| **Process and automation mining** | Queue time, handoffs, approvals, repetitive work, intervention records | Workflow-event analyzers; approved periodic windows and after intervention, release, incident, or repeated queue breach | Automation candidates, tool/skill proposals, removed ceremonial gates | Automating legitimate checks merely because they create latency |

Every miner's deployment record must declare the collector identity/version, source allowlist, event and scheduled refresh triggers, maximum staleness, backoff and failure behavior, retention window, and the condition that disables collection. “Continuous” means lifecycle-continuous and event-responsive, not indiscriminate always-on surveillance. A stale or failed collector lowers coverage and may force abstention; it must never be represented as fresh negative evidence.

These names are a proposed architecture, not a claim that the literature has validated one canonical mining taxonomy.

## 3. Evidence-item contract

Every mined item must be machine-readable and reviewable. At minimum it records:

```text
item_id
claim_or_observation
source_uri_or_artifact_id
source_type_and_version
collection_time
collector_identity_and_toolchain
access_authority_or_consent_basis
content_hash_or_integrity_reference
scope_and_population
freshness_or_expiry
confidence_and_method
known_uncertainty
contradictions_and_dependencies
sensitivity_and_retention_class
allowed_uses
proposed_effect_on_intent_blueprint_or_action
```

W3C PROV-O supplies a general vocabulary for representing and exchanging provenance across systems; it does not guarantee that a trace is complete, truthful, private, or sufficient for assurance ([W3C PROV-O](https://www.w3.org/TR/prov-o/)). SLSA and OpenInference remain narrower production- and trace-oriented controls in the parent papers.

## 4. Control loop

1. **Authorize and scope.** Resolve access, consent, purpose, retention, consequence tier, and prohibited sources before collection.
2. **Collect and normalize.** Gather evidence with immutable identifiers, versions, timestamps, and source classifications.
3. **Deduplicate and preserve provenance.** Keep source lineage and disagreement; do not collapse repetition into independent confirmation.
4. **Infer bounded hypotheses.** Produce provisional preference, intent, context, risk, architecture, and opportunity models with uncertainty.
5. **Attack the synthesis.** Run contrary-source search, adversarial critique, independence checks, privacy review, and manipulation probes.
6. **Probe selectively.** Run the smallest reversible experiment or query that discriminates among live hypotheses.
7. **Abstain or escalate.** Route low-confidence, value-conflicted, unauthorized, private, high-consequence, or weakly reversible cases to the named authority.
8. **Act inside the envelope.** Translate accepted technical findings into blueprint changes, executable constraints, tests, plans, or staged implementation.
9. **Observe outcomes and reconcile.** Feed results, incidents, corrections, and intervention records back into the evidence graph.
10. **Expire and delete.** Revalidate stale inferences and enforce retention, deletion, correction, and revocation obligations.

Selective prediction research demonstrates a formal risk–coverage trade-off in bounded classification/regression settings, including an explicit reject option; it does not validate confidence thresholds for autonomous software governance ([Geifman and El-Yaniv, 2019](https://proceedings.mlr.press/v97/geifman19a.html)). Thresholds in this control therefore require task-specific calibration and preregistration.

A separate formal result shows that observed behavior does not generally identify a unique reward function separately from assumptions about the agent's planning algorithm; simplicity alone can prefer degenerate explanations ([Armstrong and Mindermann, 2018](https://proceedings.neurips.cc/paper_files/paper/2018/hash/d89a66c7c80a29b1bdbab0f2a1a94af8-Abstract.html)). Taste mining must therefore expose its assumptions and can never treat behavioral evidence as self-authenticating intent.

## 5. Taste mining is provisional preference learning

Taste is not reduced to a single reward score. The system may infer a **provisional preference model** from explicit comparisons, chosen and rejected alternatives, edits, style artifacts, and authorized interaction history. Explicit current direction outranks inferred history. Contradictory preferences remain visible rather than averaged into false consensus.

Christiano et al. showed that pairwise human comparisons could train reward models for bounded simulated reinforcement-learning tasks with substantially less feedback than labeling every interaction. That study supports the narrow premise that preferences can sometimes be learned from sparse comparisons; it does not establish reliable product taste, organizational legitimacy, transfer to software delivery, or permission to profile people ([Christiano et al., 2017](https://proceedings.neurips.cc/paper/2017/hash/d5e2c0adad503c91f91df240d0cd4e49-Abstract.html)).

Taste mining must therefore provide:

- opt-in or otherwise valid authority for personal data;
- visible source history and correction controls;
- deletion and retention controls;
- uncertainty and disagreement, including multiple stakeholder models;
- protected-attribute and proxy-discrimination review;
- option diversity so the model does not trap users in past choices;
- a ban on silently converting inferred taste into goals, prohibitions, or risk tolerance.

## 6. Human exception policy

Routine human labor is not the control objective. The default inside a validated envelope is autonomous research, synthesis, implementation, checking, and reconciliation. A human or designated institution is required when at least one registered trigger fires:

1. **Normative authority:** establishing or changing goals, prohibitions, rights trade-offs, or risk tolerance.
2. **Private or inaccessible context:** evidence cannot lawfully or technically be obtained by the system.
3. **Contested preference:** materially affected authorities disagree and no authorized resolution rule applies.
4. **Low confidence or contradiction:** calibrated evidence falls below the registered action threshold.
5. **Privacy, high consequence, or weak reversibility:** collection, inference, retention, sharing, or action crosses a registered privacy, legal, security, financial, safety, release, deployment, or reversibility boundary—even when the underlying data is lawfully accessible.
6. **Residual-risk acceptance:** a named accountable authority must accept unresolved exposure.
7. **Control failure:** provenance, independence, integrity, containment, veto, or recovery evidence is missing or compromised.

A trigger requests a **decision packet**, not open-ended manual reconstruction. The packet contains the live options, evidence graph, disagreements, expected consequences, reversibility, recommendation, confidence, and exact authority requested. Human intervention is measured as an outcome and used to improve the envelope; it is not treated automatically as failure or virtue.

## 7. Governance and privacy constraints

NIST AI RMF 1.0 recommends documented human–AI roles, differentiated oversight responsibilities, external feedback processes, regular assessment, post-deployment monitoring, appeal, override, recovery, and change management. It is voluntary guidance and does not prescribe this mining architecture or sparse-human operating model ([NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1)).

The mining fabric must enforce:

- least-privilege collectors and source allowlists;
- purpose limitation, minimization, retention, and deletion;
- untrusted-content isolation and prompt-injection defenses;
- provenance and integrity protection separate from semantic correctness;
- independent audit of sensitive or consequential inferences;
- affected-party feedback, appeal, correction, and remedy;
- no autonomous revision of normative intent from telemetry;
- no release when required evidence or authority is absent.

## 8. Evaluation obligations

The linked protocol must compare a mining-enabled treatment with controls that have equal tools, source access, compute, and assurance budgets. It must measure:

- human research/specification/review/intervention time per accepted work unit;
- discovery precision, recall, value, timing, and source diversity;
- preference-prediction accuracy, calibration, disagreement, correction, and staleness;
- provenance completeness and integrity failures;
- privacy/security incidents and unauthorized source use;
- false-confidence and abstention coverage/risk curves;
- requirements and constraint omissions;
- independent-oracle quality and common-mode escape;
- protected outcomes, severe tails, reversibility, and meaningful control;
- whether benefits persist after counting collection, curation, assurance, recovery, and governance costs.

> `INFORMED HYPOTHESIS` The mining fabric is useful only if it reduces human intervention burden or improves discovery without breaching protected quality, security, privacy, authority, and recovery outcomes.

Reject or narrow the design for a stratum if it increases unauthorized profiling, source manipulation, normative drift, omitted constraints, severe failures, or total cost; if calibrated abstention cannot keep risk within the frozen cap; or if humans must reconstruct the work manually to exercise veto and recovery.

## 9. Epistemic disposition

Direct evidence supports only adjacent mechanisms: sparse preference learning in bounded simulations, reject-option risk–coverage trade-offs in supervised tasks, provenance representation, and lifecycle feedback/monitoring guidance. No mapped source demonstrates the full mining taxonomy, automatic recovery of contested values, or superiority of sparse-human persistent agent organizations. Those claims remain hypotheses or frontier propositions until the operational protocol is executed.