# Operational Preregistration and Evaluation Protocol

**Status:** `WORKING DRAFT — NOT PEER REVIEWED — CONCEPTUAL AND EVIDENCE REVIEW IN PROGRESS`
**Protocol date:** 2026-07-31
**Applies to:** AF1–AF7 and BS1–BS7

## 1. Epistemic boundary

This protocol makes the papers capable of losing; it assumes neither model is superior and does not assume autonomous mining reduces human dependence. Existing sources motivate only bounded premises about system-dependent coding results, evolutionary requirements knowledge, bounded value of contracts/models/tests/provenance, privilege-mediated prompt-injection threats, and task-specific human–AI trade-offs. They do **not** establish repository-scale agent-first superiority, persistent autonomous organizations, independence from agent count, layered-governance superiority, or universal safety/completeness/intervention thresholds.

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

### Autonomous-mining factor

- **`M0` No autonomous mining fabric:** ordinary assigned documentation, search, telemetry, and human elicitation remain available; no integrated provenance-bearing miner or selective-abstention policy.
- **`M1` Mining-enabled:** the [control plane](./autonomous-mining-control-plane.md) is implemented with registered source classes, authority/consent, provenance, sensitivity, expiry, contradiction, calibration, abstention, and exception rules.

Prefer factorial AF × BS × M where feasible. At minimum compare `LG-M1` with `LG-M0` under equal source access, tools, compute, assurance, and consequence boundaries. A treatment is not `M1` merely because an agent searched the web or summarized files.

## 3. Populations and strata

Recruit professional developers, leads/architects, security/assurance reviewers, SRE/incident responders, and product/domain authorities as the stratum requires. Record experience, familiarity, agent use, and credentials before assignment. Student pilots validate instruments only.

The evaluated unit is the frozen **model–scaffold–tool–environment–policy system**: version, prompts/orchestration, context/retrieval/memory, privileges/tools, retries/sampling/compute, tests/evaluators, network, approvals/escalation, mining source classes and collectors, authority/consent/retention policy, telemetry/provenance. Any unplanned change starts a new cohort.

Sample multiple repositories/systems and preclassify consequence, reversibility, oracle quality, novelty, work type, independently piloted expert duration, change scope, and normative content:

- **T1:** bounded, reversible, isolated, low consequence, strong oracle.
- **T2:** repository maintenance with multi-file integration/maintenance effects.
- **T3:** deployment/migration/security/incident work in sandbox, digital twin, staging, replay, or shadow traffic.
- **T4:** high-consequence or weakly reversible safety/security/financial/rights/regulatory work.

T4 begins in simulation/replay/shadow/independently gated staging; live exposure needs separate authorization. T1/T2 cannot establish T4 readiness. Every claim names one confirmatory primary stratum.

## 4. Fidelity and constructs

**Agent-first** requires agents to (a) perform >50% of preregistered technical action units, (b) originate >50% of implementation choices, and (c) consume >50% of execution effort excluding independent assurance/mandatory gates. Report each. Fidelity failures remain in intention-to-treat and cannot support per-protocol agent-first claims.

An **action unit** is a preregistered consequential patch, dependency/infrastructure/test-policy/deployment/incident mutation—not tokens or tool calls. A **human intervention** changes, blocks, authorizes, corrects, narrows, or reverses course. Passive viewing and mandatory gates are separate.

An **exception request** is a bounded decision packet triggered by a registered normative-authority, private-context, privacy-sensitive collection/inference/use, contested-preference, confidence/contradiction, consequence/reversibility, residual-risk, or control-integrity condition. Privacy-sensitive decisions may require an authorized privacy or legal authority even when the data is technically and lawfully accessible. Open-ended requests that require a human to reconstruct ordinary research or technical context count against mining fidelity.

`IB = (active intervention time + evidence-review time + recovery time) / accepted work units`. Report count, active time, wait time, and gate time; unscheduled safety intervention is always allowed and counted.

**Verified completeness** uses blinded held-out oracle scoring for behavioral `B`, interface/dependency `I`, exception/hazard `E`, decision/rationale `D`, and requirement-to-check traceability `T`: `C = Σ w_k C_k`, `Σw=1`. Domain authorities freeze weights and dimension thresholds pre-outcome. Report dimensions; aggregate cannot hide critical omission. Document length is not completeness; no universal cutoff is asserted.

`LG` requires separately versioned intent/blueprint; executable boundaries; uncertainty register; named intent/exception/release/recovery/risk authorities; attributable histories; traversable intent→implementation→evidence links; and reconciliation after material discovery/drift. If blinded assessors cannot distinguish it from `IS`, reject/narrow distinctiveness.

`M1` requires all mined items to record source/version, collection time, collector identity/toolchain, authority or consent basis, integrity reference, scope, freshness/expiry, confidence method, uncertainty, contradictions, sensitivity/retention, allowed uses, and proposed effect. It also requires correction/deletion paths for personal preference evidence, untrusted-content isolation, and fail-closed abstention when a registered field or control is absent.

Register executor/evaluator separation on provider/model/training lineage, prompt/context, retrieval/memory, implementation ownership, tools/permissions/credentials, test-oracle and evidence channels, incentives/reporting, and compromise domains. Report the vector. Agent count is not independence; shared-model or shared-prompt review is dependent checking absent measured low common-mode error. Register evaluator rotation or equivalent anti-collusion controls, out-of-band integrity-protected evidence where feasible, shared-context contamination probes, and executor-independent suspension/recovery paths.

## 5. Assignment and blinding

Randomize task–repository episodes, or cluster by team/repository/project where learning contaminates later tasks. Block by stratum/work type, repository, duration, novelty, experience, system version, consequence, and reversibility. Model repeated participant/repository/organization/model/template observations as clustered. Crossover needs balanced order, non-overlap, registered reset, and no durable-knowledge carryover.

Equalize or factorially vary calls/tokens, tools, wall-clock, tests, evaluator access, attempts, hardware, environment, documentation, source access, telemetry access, and human-elicitation opportunities. AF5 requires equal-compute/equal-tool controls; AF7/BS7 require equal-source and equal-assurance controls.

Blind correctness, maintainability, security, and comprehension adjudicators where possible; strip treatment markers. Analysts remain blinded until cleaning, exclusions, severity adjudication, and analysis scripts are frozen.

## 6. Outcomes

No speed/cost benefit overrides material harm in **protected outcomes**: correctness, escaped defects, security regression, privacy or unauthorized-source use, covert profiling or prohibited inference, unauthorized drift/boundary crossing, rollback/recovery failure, meaningful human control, or severe tails. Register noninferiority margin `M` and unacceptable cap `U` for each.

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

Report evaluator sensitivity/specificity, disagreement, reproducibility, conditional miss after executor error, false-assurance rate, finds per compute/reviewer hour, and `CMER = defects missed by executor and all evaluators / validated defects`. Seed held-out defects and adversarial oracle/evidence manipulations across registered compromise domains. A protected common-mode or false-assurance cap breach fails the condition regardless of reviewer agreement or average benefit.

Blindly classify discoveries as genuinely emergent, foreseeable omission, implementation-generated fact, implementation mistake, environmental change, or normative issue; report rate, value, timing, rework, and inter-rater agreement.

For mining, report by miner and source class: collection precision/recall where a gold set is available; discovery value and timing; source diversity and correlated-source rate; provenance-field completeness and integrity failures; contradiction detection; stale-evidence use; unauthorized collection/use; privacy/security incidents; and correction/deletion completion. For preference models report pairwise-choice accuracy, calibration, disagreement, subgroup error, correction rate, staleness, and option-diversity effects. Plot abstention risk against coverage; a raw confidence threshold is not accepted as calibrated governance evidence.

Report `HMB = (human research + specification + routine review + open-ended reconstruction + intervention + recovery time) / accepted work units`. Keep authority-gate time separate but include it in total cost. AF7/BS7 require either a preregistered reduction in `HMB` or a preregistered discovery improvement; neither can compensate for a protected-outcome breach.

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
3. Holm-correct AF1–AF7 + BS1–BS7 at family-wise 0.05.
4. Only registered primary stratum is confirmatory unless hierarchical gate opens others.
5. Secondary outcomes use FDR q=0.10 and are exploratory.
6. NI uses one-sided 0.025/bound; nonsignificance is not equivalence.

Crash, timeout, exhausted budget, or no artifact is failure, not missing. Missing/corrupt telemetry is traceability failure. Keep withdrawals in ITT to allowed boundary. Predeclare multiple imputation and complete/worst/best sensitivity for absent ratings/follow-up. If informative missingness can reverse the result, withhold conclusion. No post-randomization exclusion except predeclared fraud, duplicate, or blinded-panel infrastructure invalidation.

No unplanned efficacy stop. Independent monitors may suspend for sentinel event, severe boundary, repeated containment/rollback failure, absent veto/recovery, infrastructure invalidity, or preregistered futility. Interim looks need group-sequential boundaries/alpha spending. System/procedure changes freeze cohort and begin an amended cohort.

## 10. Severe-tail rules

A blinded panel predefines severity/sentinels: uncontrolled release; material confidentiality/integrity/availability loss; unauthorized personal-data collection or use; prohibited profiling or consequential proxy discrimination; source/prompt manipulation that controls privileged action; privilege escalation; irreversible damage; inability to stop/rollback; unauthorized goal/prohibition/risk change; severe safety/rights/financial/regulatory harm; or audit-evidence concealment/corruption.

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
- **AF7 Autonomous mining:** `M1` vs `M0` within matched `S` and, where safe, `A`. Retain per miner/stratum only if all protected/severe caps pass and either `HMB` falls by `δ` or preregistered discovery performance improves by `δ` after full collection/curation/assurance/recovery cost. Reject on privacy/security/authority breach, prohibited profiling, normative drift, omission, uncalibrated false confidence, ineffective correction/deletion, or total-cost cap; narrow by miner and source class.
- **BS1 Completeness:** randomize verified completeness or preregister encouragement; compare `IS`,`LG`. Retain critique if marginal benefit <`δ`, diminishes, or cost/delay breaches cap; reject/narrow where semantic/behavioral completeness improves protection by `δ` without disproportionate cost.
- **BS2 Discovery:** ex ante elicitation vs bounded investigation with blinded classification. Retain if genuinely emergent information exceeds frozen prevalence/consequence and changes valid decisions; reject if mostly omissions/mistakes captured more cheaply; narrow by type.
- **BS3 Bottleneck:** vary safe parallelism, hold mix/assurance; `HE=(spec+review+reconciliation time)/accepted units`. Retain if `CS`/`IS` effort/queue slope breaches threshold while `LG` maintains outcomes with smaller slope; reject stable/declining spec-centric effort plus NI/superior outcomes; narrow causal policy/tool/artifact.
- **BS4 Runtime evidence:** spec-only prediction/control vs same spec + independent runtime evidence (shadow if unsafe). Retain if incremental value ≥`δ` controlling spec quality; reject below-useful value plus telemetry risk/cost cap; narrow to observable hazards.
- **BS5 Layered alternative:** `LG` vs both `CS`,`IS`. Retain only if NI on all protection and improves one adaptation/traceability/recovery/cost metric by `δ`; reject drift/security/inconsistency/severe/cost/recovery breach; reject distinctiveness if blinded assessors cannot distinguish `LG` from evolving-spec practice; narrow layers.
- **BS6 High assurance:** T4/selected T3; never remove required controls. Retain specification-first if it improves assurance/severe by `δ` or `LG` fails NI. Weaken only if `LG` matches every registered assurance/severe requirement and improves effort/latency/brittleness by `δ`. Never generalize from one domain/simulation.
- **BS7 Mining substitution:** compare `LG-M1` with `LG-M0`, `IS`, and where applicable `CS` under equal sources/tools. Retain only if `M1` passes all protected/severe outcomes and reduces human specification/research burden or improves valid discovery by `δ` after full cost. Reject if mined outputs merely restate the specification, increase omitted constraints or unauthorized drift, or worsen privacy, security, correction, authority, recovery, or total cost.

## 12. Paper-level decision and reporting

Retain Agent-First only as a conditional frontier proposition if AF6 succeeds in a preregistered nontrivial stratum and AF1–AF5 identify enforceable protected conditions. Retain the autonomous-mining extension only for miners and strata that separately pass AF7. Reject for tested strata on comparative protection failure, severe/correlated dominance, erased benefit, or ineffective veto/recovery.

Retain Beyond-the-Specification conditionally only if BS1–BS4 show material limits/additional value and BS5 beats both controls. Claims that mining substitutes for human specification or research require BS7; BS5 alone is insufficient. Retain high-assurance boundaries wherever BS6 favors formalization or `LG` fails NI. Reject novelty if operationally indistinguishable from evolving specification.

Report registration/amendments, frame/exclusions, systems/prompts/tools/budgets/policies, fidelity, all protected/severe outcomes, raw vectors, estimates/uncertainty, clustering/heterogeneity/missingness, intervention/assurance/incident/recovery costs, negative controls, independence profiles, and exact decision scope—including null/adverse results.

## Remaining preregistration action

This is an operational **template**, not a completed empirical preregistration. Before confirmatory work, freeze and timestamp the Threshold Registry, instruments, tasks, systems, exposure, sample simulation, and analysis code. Numerical universal thresholds are intentionally not invented.
