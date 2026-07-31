# Adversarial Review Notes

**Review date:** 2026-07-31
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
9. **Mining is not neutral discovery.** Source selection, ranking, telemetry, preference inference, and omission encode values and can be manipulated. Every miner needs purpose, authority/consent, provenance, uncertainty, sensitivity, expiry, correction, and prohibited-use controls.
10. **Taste-model legitimacy.** Sparse preference learning in bounded tasks does not establish that an agent can infer product taste, resolve stakeholder conflict, or profile people lawfully. Explicit current direction must outrank inferred history.
11. **Confidence laundering.** A self-reported confidence score is not a calibrated abstention policy. Risk–coverage behavior must be measured under shift and attack, and governance boundaries may require escalation regardless of confidence.
12. **Hidden human-work displacement.** A claimed reduction in human reliance fails if humans must curate sources, reconstruct context, repair mined requirements, audit privacy, or create all oracles off the books.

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

> `FRONTIER PROPOSITION` In delivery settings where agent systems meet preregistered, stratum-specific capability, security, and assurance thresholds, agents may perform most bounded technical execution. Designated human institutions would retain authority over goals, constraints, deployment boundaries, exceptions, and acceptance of residual risk. The relevant question is when this arrangement outperforms human-led and other hybrid alternatives.

> `FRONTIER PROPOSITION` Inside registered source, privacy, consequence, and reversibility boundaries, a provenance-bearing mining fabric may perform routine research, discovery, preference modeling, technical inspection, evaluation synthesis, and feedback reconciliation before requesting a bounded human decision. This is not established capability.

### Paper II

> `INFORMED HYPOTHESIS` In persistent agent-led delivery, requiring humans to encode a sufficiently complete governing specification before execution may become a bottleneck or source of false confidence when decision-relevant knowledge emerges through implementation and operation.

> `FRONTIER PROPOSITION` The alternative is not specification-free development but layered, traceable governance across living intent, executable constraints, technical models, constrained action, runtime evidence, and independent gates.

> `INFORMED HYPOTHESIS` Autonomous mining may reduce repeated human specification and research work only where evidence is authorized, preference models remain provisional and correctable, abstention is calibrated, and protected privacy, security, authority, quality, and recovery outcomes remain noninferior.

## Falsification requirements

### Paper I should be rejected or narrowed for a task class if

- agent-led execution has worse blinded risk-adjusted outcomes than human-led or hybrid execution;
- severe or correlated failures dominate throughput gains;
- verification and incident costs erase productivity gains;
- humans cannot maintain timely comprehension and enforceable veto/recovery;
- assurance is less independent, reproducible, or attributable;
- performance collapses under novelty or distribution shift.
- mining fails to reduce fully accounted human burden or valid discovery cost;
- privacy, source-integrity, profiling, preference-correction, or abstention failures breach protected caps.

### Paper II should be rejected or narrowed where

- strong iterative or spec-anchored practice already supplies the proposed adaptation;
- explicit specification becomes more valuable as agent duration, parallelism, or novelty increases;
- specification maintenance costs less than agent-discovered ambiguity and rework;
- living artifacts increase unauthorized drift, correlated error, or accountability loss;
- high-assurance domains obtain better outcomes from ex ante formalization;
- the proposed artifacts cannot be distinguished operationally from evolving specifications.
- mining merely restates assigned specifications or creates equal-or-greater curation and correction work;
- inferred taste or telemetry is allowed to mutate normative intent without authorization.

## Publication posture

Keep all artifacts marked:

> **WORKING DRAFT — NOT PEER REVIEWED — CONCEPTUAL AND EVIDENCE REVIEW IN PROGRESS**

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

- [`source-pinpoint-register.md`](./source-pinpoint-register.md) records exact quotation and page/table/clause support for 39 of 40 mapped paper entries, including the bounded contrary Becker et al. RCT, four bounded sources adjacent to autonomous mining, and one behavioral-preference identifiability limit. A public university-hosted IEEE scan cleared BS-S12 (Lehman). AF-S11 (Seto/Simplex) remains blocked because the publisher body is inaccessible and the discovered author-hosted copy is dead. METR claims used for release-stable evidence now rely on arXiv v4 and an official repository release commit; the exact live-page 16-hour threshold is excluded rather than laundered into an immutable claim.
- [`complete-spec-doctrine-corpus.md`](./complete-spec-doctrine-corpus.md) records five directly inspected, source-pinned doctrinal artifacts: GitHub Spec Kit, Tessl, Allegro, Piskala, and OMG MDA. Piskala is counted as taxonomy, not endorsement. The corpus supports narrower specification-as-primary-controller positions while showing that the strongest modern advocacy/practice sources retain iteration and feedback; frozen prior completeness remains an analytic limiting case.
- [`preregistration-evaluation-protocol.md`](./preregistration-evaluation-protocol.md) operationalizes AF1–AF7 and BS1–BS7 with comparators, populations, task strata, formulas, protected-outcome noninferiority gates, observation periods, severe-tail suspension, multiplicity, missingness, and retain/narrow/reject decisions. It deliberately leaves task-specific numerical margins blank until investigators freeze a timestamped Threshold Registry before data collection.

These controls remove the absence-of-any-corpus, BS-S12, and material dynamic-METR blockers for internal drafting.

## Autonomous-mining amendment review

The 2026-07-31 amendment adds a [control plane](./autonomous-mining-control-plane.md), four source-pinned adjacent mechanisms, one source-pinned preference-identifiability limit, `M0`/`M1` treatment definitions, AF7/BS7 rejection rules, a human-burden metric, mining-fidelity fields, privacy/profiling sentinels, preference correction/deletion requirements, and risk–coverage evaluation. This repairs the architectural omission of taste mining, research mining, and related continuous miners, but it does not validate them.

Publication remains blocked unless reviewers can verify that:

1. every named miner is clearly a proposed function rather than an established taxonomy;
2. evidence claims stop at bounded preference learning, selective prediction, lifecycle governance guidance, and provenance representation;
3. no mined signal silently acquires normative authority;
4. `M1` is distinguishable from ordinary search and summarization;
5. human work, collection/curation cost, privacy/security failures, and correction/deletion burden are fully counted;
6. AF7 and BS7 can reject individual miners and strata even if aggregate throughput improves.

The amendment does not resolve representative-opponent, peer-reviewed-school, treatment-distinctiveness, or comparative-efficacy concerns. AF-S11 remains an inaccessible-source record but has been removed from both papers' evidence bridges, so no release claim depends on it. Scholarly/preprint release is still not cleared: remaining gates include independent scholarly/method review and, for confirmatory empirical claims, a selected design with a frozen task-specific Threshold Registry, exposure, instruments, systems, power analysis, and analysis code. The current protocol remains an operational template, not a completed preregistration.
