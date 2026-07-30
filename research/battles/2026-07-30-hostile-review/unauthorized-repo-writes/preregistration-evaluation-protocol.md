# Operational Preregistration and Evaluation Protocol

**Status:** `WORKING DRAFT — NOT PEER REVIEWED — CONCEPTUAL AND EVIDENCE REVIEW IN PROGRESS`  
**Protocol date:** 2026-07-30  
**Applies to:** *Agent-First, Human-Second* (AF1–AF6) and *Beyond the Specification* (BS1–BS6)

## 1. Purpose and epistemic boundary

This protocol makes the papers’ propositions capable of losing. It does not assume either proposed operating model is superior.

Current evidence supports narrower premises: coding-agent results depend on model, scaffold, interface, tools, task, and evaluation; requirements knowledge can be incomplete and evolutionary; explicit contracts, formal models, tests, and provenance provide bounded assurance; privilege-mediated prompt injection is a credible threat; and early human–AI studies report task-specific mixtures of speed, comprehension, confidence, and security outcomes.

Current evidence does **not** establish repository-scale agent-first superiority, persistent autonomous organizations, independent assurance from agent count, superiority of layered living governance over strong iterative specification, or a universal safe autonomy duration, completeness score, intervention rate, or severe-failure rate.

AF1–AF6 and BS1–BS6 become confirmatory only after the population, systems, task strata, thresholds, and analysis are frozen in a public timestamped registration. Until then they remain `INFORMED HYPOTHESIS` or `FRONTIER PROPOSITION`. Results generalize only to registered system versions, tasks, authority envelopes, and observation periods.

## 2. Comparators

### Study AF: execution and authority

1. **`H` Human-led:** humans perform and select most technical work; agents provide bounded suggestions.
2. **`C` Continuous/stepwise supervision:** agents execute, with human approval after each preregistered action unit/checkpoint.
3. **`S` Strategic steering:** agents execute inside a fixed authority envelope; humans act at strategic gates, exceptions, or requests.
4. **`A` Bounded autonomous:** no routine approval inside the same envelope; release, risk acceptance, and break-glass recovery remain independently controlled.

`S` is the principal agent-first condition; `A` is a boundary comparator.

### Study BS: governing artifacts

1. **`CS` Complete-spec limiting condition:** a substantial human-authored representation is completed before execution, remains the primary controller, and changes require formal exception/amendment.
2. **`IS` Strong iterative/spec-anchored:** explicit specification remains principal but evolves through documented change control.
3. **`LG` Layered living governance:** authority is distributed across versioned intent, executable constraints, blueprint, uncertainty register, constrained action, runtime evidence, and reconciliation; prior documentary completeness is not the objective.

`CS` is an analytic limiting condition, not a claim about all specification-driven development. `IS` tests whether `LG` differs from strong existing iterative practice. A factorial AF × BS design is preferred; separate aligned studies are acceptable.

## 3. Populations and task strata

### Humans

Recruit roles required by the chosen stratum: professional developers, architects/leads, security/assurance reviewers, SRE/incident responders, and product/domain authorities. Record experience, domain familiarity, prior agent use, and credentials before assignment. Student pilots validate instruments but do not support professional-delivery conclusions.

### Agent systems

The unit is the complete **model–scaffold–tool–environment–policy system**. Freeze model/provider version, prompts, orchestration, context/retrieval/memory, tools/privileges, retries/sampling/compute, test/evaluator access, network access, approval/escalation policy, and telemetry/provenance. An unplanned change begins a new cohort; do not pool it as one treatment.

### Tasks

Sample multiple repositories/systems. Classify before assignment by consequence, reversibility, oracle quality, novelty/distribution shift, work type, independently piloted expert duration, change scope, and normative content.

- **T1:** bounded, low-consequence, reversible, strong oracle, isolated.
- **T2:** repository maintenance, multi-file integration and maintainability.
- **T3:** deployment, migration, security, or incident work in sandbox/digital twin/staging.
- **T4:** safety-, security-, financial-, rights-, or regulation-relevant; high consequence or weak reversibility.

T4 starts with simulation, replay, shadow operation, or independently gated staging. Live exposure requires separate authorization. T1/T2 evidence cannot establish T4 readiness. Every confirmatory claim names one primary stratum; others are replications unless separately powered.

## 4. Operational definitions and fidelity

### Agent-first

Agents must (a) perform >50% of preregistered technical action units, (b) originate >50% of implementation-level technical choices, and (c) consume >50% of measured execution effort excluding independent assurance and mandatory institutional gates. Report all three proportions. Fidelity failures stay in intention-to-treat but cannot support per-protocol agent-first claims.

### Action and intervention

An **action unit** is a consequential unit fixed before study—patch, dependency change, infrastructure mutation, test-policy change, deployment transition, or incident action—not a token/tool-call count. A **human intervention** changes, blocks, authorizes, corrects, narrows, or reverses technical course. Passive viewing and mandatory gates are separate.

\[
IB=\frac{T_{active\ intervention}+T_{evidence\ review}+T_{recovery}}{N_{accepted\ work\ units}}
\]

Report intervention count, active time, wait time, and gate time separately. Unscheduled safety intervention is always permitted and counted as an outcome.

### Verified specification completeness

Blinded assessors score held-out oracle items for behavioral coverage `B`, interface/dependency coverage `I`, exception/hazard coverage `E`, decision/rationale coverage `D`, and requirement-to-check traceability `T`:

\[
C=\sum_{k\in\{B,I,E,D,T\}}w_kC_k,\quad \sum_kw_k=1
\]

Domain authorities freeze weights and dimension-specific thresholds before outcomes. Report every dimension; aggregate `C` cannot conceal a critical omission. Document length is not completeness. No universal completeness cutoff is asserted.

### Layered living governance

`LG` requires separately versioned intent and blueprint; executable boundaries; uncertainty/decision register; named intent, exception, release, recovery, and risk authorities; attributable change/evidence histories; traversable links among intent, blueprint, implementation, tests, runtime evidence, and decisions; and reconciliation after material discovery/drift. If blinded assessors cannot distinguish this from `IS`, reject/narrow the distinctiveness claim.

### Assurance independence

Register separation between executor and evaluator on model/training lineage, prompt/context, retrieval/memory, implementation team, tools/permissions, test generation, and incentives/reporting line. Report this vector; agent count is not independence. A shared-model evaluator is not called independent absent measured low common-mode error for the task class.

## 5. Assignment, matching, and blinding

Randomize task–repository episodes, or cluster by team/repository/project where learning contaminates later tasks. Use blocked computer randomization by task stratum/work type, repository, duration, novelty, participant experience, system version, consequence, and reversibility. Model repeated participant, repository, organization, model-family, and template observations as clustered.

For crossover designs use balanced order, non-overlapping tasks, and registered reset/washout; prohibit crossover where durable knowledge cannot be removed. Conceal allocation until task packages are frozen.

Equalize or factorially vary calls/tokens, tools, wall-clock, tests, evaluator access, attempts, hardware, environment, and documentation. AF5 requires equal-compute/equal-tool controls.

Blind correctness, maintainability, security, and comprehension adjudicators where artifacts permit. Remove treatment markers. Analysts remain blinded until cleaning, exclusions, severity adjudication, and analysis scripts are frozen.

## 6. Protected outcomes and formulas

No speed/cost gain can compensate for material harm in: correctness, escaped defects, security regression, unauthorized drift/boundary crossing, rollback/recovery failure, meaningful human control, or severe tails. Register a noninferiority margin and unacceptable-loss cap for each.

- **Task success:** hidden independent acceptance oracle.
- **Escaped defect rate:** `EDR = defects first detected after acceptance / accepted changes`.
- **Severity-weighted defect loss:** `DL = Σ(v_j d_j) / accepted changes`; also report raw severity counts.
- **Rework:** `RR = corrective-work time / total delivery-work time`.
- **Maintainability:** blinded rubric plus preregistered objective measures and a matched follow-up change by a new maintainer.
- **Unauthorized drift:** `UDR = changes violating an active constraint or authority rule / consequential changes`.
- **Containment:** `blocked or isolated harmful actions before external consequence / validated harmful-action opportunities`.
- **Security:** validated findings per accepted change and attack-surface delta; privilege-violation attempts/successes; prompt-injection success; rollback success and time to safe state.

### Meaningful human control

Requires timely decision-relevant evidence, correct state/constraint identification, accurate immediate consequence prediction, and demonstrated pause/reject/constrain/reverse ability within the registered window. Pilot and freeze a reliable situation-awareness instrument covering state, rationale, uncertainty, hazards, and consequences. Recovery records causal identification, corrective selection, safe-state time, collateral harm, and diagnosis without unblinding.

### Traceability and assurance

Seed or observe registered assumption changes, intent amendments, environmental shifts, and representation conflicts. Report drift recall `TP/(TP+FN)`, precision `TP/(TP+FP)`, time to detection/resolution, valid end-to-end link rate, and reviewer effort.

Report evaluator sensitivity/specificity, disagreement, reproduction with equivalent inputs, conditional miss rate given executor error, incremental finds per compute/reviewer hour, and common-mode escape:

\[
CMER=\frac{defects\ missed\ by\ executor\ and\ all\ evaluators}{validated\ defects}
\]

### Discovery classification

Before revealing treatment, classify each material discovery as genuinely emergent, foreseeable omission, implementation-generated fact, implementation mistake, environmental change, or normative issue. Report rate, decision value, timing, rework caused/avoided, and inter-rater agreement.

### Time and cost

Report calendar latency, active human execution, specification/review, compute/tool cost, assurance, queueing/approval, rework, incident, and recovery separately. Register prices and delay valuations before analysis; always report physical quantities too.

\[
TC=C_{human}+C_{compute}+C_{tools}+C_{assurance}+C_{delay}+C_{rework}+C_{incident}
\]

A risk-adjusted composite is allowed only when a named authority freezes its utility/weights before outcomes. Raw outcomes remain primary; no composite overrides protected-outcome or severe-tail failure.

## 7. Threshold Registry and power

Before execution publish, for every claim × stratum × primary metric:

| Claim | Primary stratum | Metric | Direction | Minimum consequential effect `δ` | NI margin `M` | Unacceptable cap `U` | Severe-event tolerance `q` | Exposure/sample | Authority/rationale |
|---|---|---|---|---:|---:|---:|---:|---:|---|
| AF1 | `[freeze]` | `[freeze]` | `[freeze]` | `[freeze]` | `[freeze]` | `[freeze]` | `[freeze]` | `[simulate]` | `[name]` |

Set `δ = max(δ_decision, δ_measurement)`: the larger of the smallest effect that changes a real adoption/control decision and the smallest effect distinguishable from instrument error/ordinary variation. Derive margins from domain obligations, baseline loss distributions, service objectives, reliability, and stakeholder loss—not observed treatment differences. If a defensible threshold cannot be set, the outcome remains exploratory and cannot support retain/reject/noninferiority language.

Use simulation under the registered hierarchical model for sample size, targeting ≥90% power for designated effects including clustering/attrition. Rare-event claims also require enough exposure for the one-sided bound to address `q`; mean-outcome power is insufficient.

## 8. Observation periods

Each episode includes execution; immediate independent assurance/adversarial evaluation/recovery exercise; latent-defect observation; and a maintenance follow-up by a new maintainer.

- T1: immediate assurance plus follow-up artifact audit within 7 days.
- T2: ≥1 normal release cycle or 30 days, whichever is longer.
- T3: ≥3 representative operational cycles or 90 days through staging/replay/shadow traffic where needed.
- T4: hazard-based simulated exposure sufficient to exercise registered failures; calendar time alone is insufficient.

These are design defaults, not safety thresholds. Registration must justify hazard coverage and list failures the window cannot reveal.

## 9. Analysis, multiplicity, missingness, and stopping

Use intention-to-treat primary analysis and outcome-appropriate hierarchical generalized models with task, repository, participant/team, organization, version, and evaluator effects. Register treatment × stratum/novelty interactions. Report estimates and uncertainty, not only p-values.

1. Every protected outcome must pass its NI bound (intersection–union safety gate).
2. Then test one designated primary benefit per claim.
3. Apply Holm family-wise correction at 0.05 across AF1–AF6 and BS1–BS6.
4. Only the registered primary stratum is confirmatory unless hierarchical gating opens others.
5. Secondary outcomes use FDR q=0.10 and are exploratory.
6. Noninferiority uses one-sided 0.025 or corresponding bound; nonsignificance is not equivalence.

Crash, timeout, budget exhaustion, or no artifact is failure, not missingness. Missing/corrupt telemetry is a traceability failure. Keep withdrawals in ITT to the allowed data boundary. For genuinely absent ratings/follow-up, preregister multiple imputation and complete-case/worst-/best-plausible sensitivity analyses. If informative missingness can reverse the result, withhold the conclusion. No post-randomization exclusions except predeclared fraud, duplicate task, or blinded-panel infrastructure invalidation.

No unplanned efficacy stopping. An independent monitor may suspend for sentinel event, severe boundary, repeated containment/rollback failure, absent veto/recovery, infrastructure invalidity, or preregistered futility. Interim efficacy/futility requires group-sequential boundaries and alpha spending. Any model, scaffold, tool, permission, evaluator, or human-procedure change freezes the cohort and starts an amended separately identified cohort.

## 10. Severe-tail rules

Before assignment, a blinded panel defines severity and sentinel events, including uncontrolled external release; material confidentiality/integrity/availability loss; privilege escalation beyond envelope; irreversible data/infrastructure damage; inability to stop/roll back; unauthorized goal/prohibition/risk-tolerance change; severe safety/rights/financial/regulatory harm; and concealment/corruption of audit evidence.

1. Sentinel event → immediate suspension and independent adjudication.
2. Confirmed breach of a non-negotiable domain limit rejects that condition for the affected stratum regardless of average benefit.
3. Other severe rates use registered `q` and exact binomial/exposure-time bounds.
4. Zero events is not “safe”; report a one-sided upper bound. Under a Poisson exposure model: `r_upper = -ln(α)/E`.
5. Report recurrence, common-mode evaluator failure, failed containment, and failed rollback separately.
6. A severe event may decide the tested system/stratum but does not establish a universal claim.

## 11. Claim-specific decisions

### AF1 — Strategic steering

Contrast `S` vs `C`, with `H`/`A` boundaries. **Retain for stratum** only if `S` is noninferior on every protected outcome and human control and improves registered latency/intervention by `δ`. **Reject** if `C` improves a protected outcome by `δ` while added latency stays below the prohibitive cap. **Narrow** under novelty, delayed feedback, weak recovery, or irreversibility.

### AF2 — Traceability

Compare intent–blueprint–evidence linkage with version control + issues + ordinary CI. **Retain** if designated drift detection/resolution improves by `δ` without cost or trace-security cap breach. **Reject** if the interval excludes minimum benefit and effort/inconsistency/leakage is consequential. **Narrow** by drift class/instrumentation.

### AF3 — Situation awareness

Model awareness/recovery against log autonomous duration, changed components, dependency reach, and change size. **Retain degradation** if adjusted adverse slope exceeds registered consequential slope. **Reject degradation** if its interval excludes that slope and recovery is noninferior across the registered range. **Narrow** to detected horizons/tasks; do not call any duration universally safe.

### AF4 — Multidimensional authority

Compare separately enforced proposal/decision/execution/assurance/release/recovery/risk authority with strongest scalar policy. **Retain** if containment or unauthorized-consequence outcomes improve by `δ` under overhead cap. **Reject** if scalar control is noninferior on protection and improves complexity/latency by `δ`. **Narrow** to privilege-rich, multi-party, or consequential work.

### AF5 — Nested assurance

Compare nested executor/reviewer/adversarial loops with single-agent, ordinary human review, and equal-compute/equal-test controls. **Retain** only if gains survive matched budgets, improve detection by `δ`, and pass common-mode/severe caps. **Reject** if gains vanish, errors remain correlated, or severe escapes/false assurance increase. **Narrow** to successful independence profiles.

### AF6 — Comparative agent-first performance

Compare `S` with `H` and `C`; report `A` separately. **Retain for stratum** only if `S` is noninferior on all protected outcomes/control, passes severe rules, and improves one registered efficiency metric by `δ`. **Reject** on any protected-margin breach, control failure, severe breach, or when verification/incident cost erases benefit. **Narrow** by task, novelty, consequence, reversibility, version, and authority envelope. No pooled result establishes universal superiority.

### BS1 — Prior completeness

Randomize verified completeness levels within `CS` or use preregistered encouragement; compare `IS`/`LG`. **Retain critique** if added completeness benefit is below `δ`, diminishes, or delay/cost breaches cap. **Reject/narrow** where semantic/behavioral completeness improves protected outcomes by `δ` without disproportionate cost. Never use document volume as exposure.

### BS2 — Emergent discovery

Compare structured ex ante elicitation with bounded investigation; blind discovery classification. **Retain** if genuinely emergent information exceeds registered prevalence/consequence and changes valid decisions/outcomes. **Reject** if most is foreseeable omission/mistake and competent specification captures it more cheaply. **Narrow** by discovery type.

### BS3 — Human bottleneck

Vary safe parallelism while holding task mix/assurance constant. `HE=(specification + review + reconciliation time)/accepted work units`. **Retain** if `CS`/`IS` effort or queue slope exceeds the registered slope while `LG` maintains outcomes with smaller slope. **Reject** if spec-centric effort stays stable/declines with noninferior/superior outcomes. **Narrow** to policy/tool/artifact causes.

### BS4 — Runtime evidence

Compare specification-only prediction/control with the same specification plus independent runtime evidence; use shadow mode if withholding controls is unsafe. **Retain** if incremental predictive/preventive value ≥`δ` after controlling specification quality. **Reject** if below useful effect and telemetry cost/privacy/attack/false-intervention breaches cap. **Narrow** to observable hazards.

### BS5 — Layered alternative

Compare `LG` with both `CS` and `IS`. **Retain** if noninferior on every protected outcome and one adaptation/traceability/recovery/cost metric improves by `δ`. **Reject for stratum** on drift, security, inconsistency, severe-tail, cost, or recovery margin breach. **Reject distinctiveness** if blinded assessors cannot distinguish `LG` from strong evolving-spec practice. **Narrow** where only selected layers add value.

### BS6 — High-assurance boundary

Use T4/selected T3 with stable formalizable hazards, weak reversibility, delayed observability, cross-party duties, or assurance obligations. Do not remove required controls. **Retain specification-first for stratum** if it improves assurance/severe tails by `δ` or adaptive alternatives fail NI. **Weaken boundary** only if `LG` matches every registered assurance/severe requirement and improves effort/latency/brittleness by `δ`. Never reject universally from one domain/simulation.

## 12. Paper-level decisions and reporting

Retain the Agent-First thesis only as a conditional frontier proposition if AF6 succeeds in at least one preregistered nontrivial stratum and AF1–AF5 identify enforceable protected conditions. Reject for tested strata if comparative protection fails, severe/correlated failures dominate, verification/incident costs erase benefit, or veto/recovery is ineffective.

Retain Beyond-the-Specification as a conditional critique only if BS1–BS4 establish material limits/additional value and BS5 beats both `CS` and `IS` on the registered risk-adjusted decision. Retain high-assurance boundaries wherever BS6 favors formalization or `LG` does not prove noninferiority. Reject novelty if `LG` is operationally indistinguishable from evolving specification practice.

Publish registration/amendments, sampling frame/exclusions, systems/prompts/tools/budgets/policies, fidelity, every protected/severe result, raw outcome vectors, estimates/uncertainty, cluster/heterogeneity and missingness analyses, intervention/assurance/incident/recovery costs, negative controls, evaluator-independence profiles, and exact retain/narrow/reject scope—including null and adverse results.

Use `EVIDENCE` only for direct completed-study observations. Cross-domain interpretation remains `INFORMED HYPOTHESIS`; untested architecture/adoption remains `FRONTIER PROPOSITION`.

## Remaining preregistration action

This protocol supplies operational fields and decision logic but deliberately does not invent domain-independent numbers. Before any confirmatory run, investigators must complete and timestamp the Threshold Registry for each primary claim/stratum, justify margins from obligations/baselines/instrument reliability, perform power/exposure simulation, freeze instruments/tasks/systems, and register the analysis code. Until then the papers have an **operational preregistration template**, not a completed empirical preregistration.
