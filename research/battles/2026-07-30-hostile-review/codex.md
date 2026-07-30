# A. Verdict

**Reject for preprint release.**

The repository is acceptable only as a public working-draft research agenda. The two papers are substantially more cautious than the repository-wide thesis, but neither presently supports a publishable empirical or causal conclusion.

The decisive defects are:

1. Paper II attacks an admitted analytic limiting case without demonstrating that a consequential school actually endorses it.
2. Paper I proposes an operating model without operational capability, authority, independence, or risk thresholds.
3. Neither paper has preregisterable hypotheses: treatments, estimands, minimum effects, tail-risk rules, and decision thresholds remain unspecified.
4. The source maps explicitly fail the repository’s own drafting gate.
5. Benchmark evidence concerns bounded issue resolution or short, automatically scored work—not production delivery.
6. Governance omits affected publics, contestability, labor displacement and deskilling, privacy accounting, environmental cost, and concrete liability analysis.
7. The README states a forecast as the repository thesis while both papers deny having evidence for that forecast.

This is not curable by adding caveats alone. It requires a defined target corpus, operational constructs, systematic literature work, and comparative empirical designs.

---

# B. Top release-blocking findings

| Severity | File:lines | Defect | Why it matters | Required repair |
|---|---|---|---|---|
| Critical | [README.md:26]([REDACTED_HOME]/Desktop/agent-nextgen-sdlc/README.md:26), lines 26–46 | “The next-generation SDLC **will be** agent-first” is an unconditional forecast. | Contradicts both papers’ conditional propositions and the repository’s own evidence audit. No population, horizon, adoption mechanism, or outcome criterion exists. | Replace with the conditional repository thesis in §G. |
| Critical | [beyond-the-specification.md:19]([REDACTED_HOME]/Desktop/agent-nextgen-sdlc/papers/beyond-the-specification.md:19), lines 19–27, 174–182 | The criticized doctrine is an analytic limiting case with no representative adherents. | A critique cannot establish practical relevance against a position that may have no material proponents. Iterative requirements and spec-anchored practice already absorb much of the proposed alternative. | Assemble and preregister a target corpus; code actual methods for timing, completeness, authority, mutability, and enforcement. Otherwise recast as design-space analysis, not critique. |
| Critical | [claim-source-map-beyond-specification.md:3]([REDACTED_HOME]/Desktop/agent-nextgen-sdlc/research/claim-source-map-beyond-specification.md:3), lines 3–8; [claim-source-map-agent-first.md:3]([REDACTED_HOME]/Desktop/agent-nextgen-sdlc/research/claim-source-map-agent-first.md:3), lines 3–8 | Both maps explicitly say they fail the repository drafting gate. | Sources lack quotations or page/table/clause pinpoints; claim entailment cannot be independently audited. | Add version, publication type, exact location, inspected text, claim, and transfer limit for every source. |
| Critical | [agent-first-human-second.md:154]([REDACTED_HOME]/Desktop/agent-nextgen-sdlc/papers/agent-first-human-second.md:154), lines 154–165; [beyond-the-specification.md:188]([REDACTED_HOME]/Desktop/agent-nextgen-sdlc/papers/beyond-the-specification.md:188), lines 188–199 | “Falsifiers” are qualitative weakeners. | Every result can be rationalized after observation. “Risk-adjusted,” “prohibitive,” “consistently,” “independent,” and “superior” have no scoring rules. | Define estimands, non-inferiority/superiority margins, observation windows, multiplicity correction, missing-data rules, and severe-tail stopping criteria before data collection. |
| Critical | [agent-first-human-second.md:15]([REDACTED_HOME]/Desktop/agent-nextgen-sdlc/papers/agent-first-human-second.md:15), lines 15–21, 36–48 | Eligibility for “agent-first” depends on unspecified capability, security, and assurance thresholds. | The thesis selects systems after seeing performance and is therefore circular: successful systems “meet thresholds”; failures can be declared ineligible. | Predefine thresholds independently for implementation, verification, release, recovery, security, privacy, and human-control performance. |
| High | [agent-first-human-second.md:19]([REDACTED_HOME]/Desktop/agent-nextgen-sdlc/papers/agent-first-human-second.md:19), lines 19–21, 50–66 | Narrow benchmark and assistant studies motivate a repository-scale operating model. | Scaffold, test oracle, task selection, context, retries, and human labor are confounded with “agent capability.” | Treat benchmark evidence only as construct-bound background. Add field experiments and prospective shadow deployments. |
| High | [agent-first-human-second.md:126]([REDACTED_HOME]/Desktop/agent-nextgen-sdlc/papers/agent-first-human-second.md:126), lines 126–136 | “Independent assurance” and meaningful control are defined rhetorically, not measured. | Same-family models can produce correlated errors; nominal veto power can be unusable under speed, scale, or information asymmetry. | Measure error correlation, evaluator overlap, detection sensitivity, veto latency, intervention success, comprehension, and rollback effectiveness. |
| High | [beyond-the-specification.md:102]([REDACTED_HOME]/Desktop/agent-nextgen-sdlc/papers/beyond-the-specification.md:102), lines 102–114 | Human specification speed is compared against agent execution speed, but total system cost is not causally modeled. | Fast generation can increase review, remediation, assurance, incident, and maintenance work. | Use end-to-end labor, compute, energy, queueing delay, defect escape, and recovery cost; identify mediation rather than using throughput alone. |
| High | [beyond-the-specification.md:136]([REDACTED_HOME]/Desktop/agent-nextgen-sdlc/papers/beyond-the-specification.md:136), lines 136–149 | The “layered alternative” is plausibly an evolving specification architecture under new names. | Without discriminating variables, the novelty and comparative treatment are undefined. | Specify artifact ownership, permitted mutation, completeness target, authority locus, reconciliation protocol, and executable fraction. |
| High | [README.md:15]([REDACTED_HOME]/Desktop/agent-nextgen-sdlc/README.md:15), lines 15–22; [agent-first-human-second.md:130]([REDACTED_HOME]/Desktop/agent-nextgen-sdlc/papers/agent-first-human-second.md:130), lines 130–136 | “Humans retain/own residual risk” risks a moral crumple zone. | A nominal approver may bear blame without knowledge, causal control, time, or institutional power. | Replace “ownership” with an allocation matrix covering vendors, deployers, executives, control designers, operators, and assurance providers. |
| High | [README.md:327]([REDACTED_HOME]/Desktop/agent-nextgen-sdlc/README.md:327), lines 327–339; [agent-first-human-second.md:150]([REDACTED_HOME]/Desktop/agent-nextgen-sdlc/papers/agent-first-human-second.md:150), lines 150–165 | Governance treats primarily internal technical risks. | Affected users, workers, communities, non-users, privacy subjects, and environmental externalities have no standing or remedy. | Add affected-public identification, impact assessment, notice, challenge, remedy, labor-transition, and energy/carbon requirements. |
| High | [validation-report.md:6]([REDACTED_HOME]/Desktop/agent-nextgen-sdlc/research/validation-report.md:6), lines 6–29 | “Validation” is structure, phrase counts, link reachability, and a blocked-phrase scan. | HTTP 200 and absence of forbidden wording do not validate citation accuracy, completeness, causal inference, or conclusions. | Rename “repository integrity report” or sharply delimit every validation claim. |
| Medium | [evidence-admissibility-ledger.md:8]([REDACTED_HOME]/Desktop/agent-nextgen-sdlc/research/evidence-admissibility-ledger.md:8), lines 8–17 | Provenance depends on temporary/private cache paths outside the repository. | Public readers cannot reproduce the claimed “independent hostile audits.” | Archive permitted inputs or describe them as unavailable, non-public provenance. |
| Medium | [README.md:366]([REDACTED_HOME]/Desktop/agent-nextgen-sdlc/README.md:366), lines 366–370 | Public repository has no license or citation metadata. | Public availability is not permission to reuse; scholarly identity and versioning are unresolved. | Add a license, authorship, conflicts, contribution attribution, version, and archival identifier before preprint release. |

---

# C. Thesis-by-thesis review

## C1. Repository-wide thesis

Current claim: the next-generation SDLC “will be agent-first and human-second.”

This is a forecast presented with grammatical certainty. It conflates:

- technical feasibility;
- organizational adoption;
- economic superiority;
- legal permissibility;
- legitimacy;
- environmental sustainability;
- and desirability.

Even strong future coding performance would not establish that organizations *will* or *should* adopt this allocation. Complementarity, regulation, insurance, professional duties, customer requirements, labor relations, or coordination costs could sustain human-led or mixed systems.

### Required test

Define an eligible population of delivery organizations and a forecast horizon. Predefine “agent-first” using shares of attributable technical work, initiated decisions, privileged actions, and release authority—not generated tokens. Measure adoption and risk-adjusted outcomes prospectively.

## C2. Paper I: Agent-First, Human-Second

The defensible thesis is conditional: bounded agents might perform most technical execution while institutions retain defined authority. The unsupported leap is from:

1. systems and benchmarks are scaffold-sensitive;
2. assistance has mixed bounded effects;
3. tool access creates security risk;

to:

4. a particular three-object, authority-decomposed architecture deserves status as the future operating model.

Premises 1–3 justify careful system evaluation. They do not select this architecture over strong human-agent joint work, continuous human technical leadership, conventional change control with automation, or other hybrids.

Important underdefinitions include “majority of measured technical work,” “initiate,” “bounded,” “legitimate,” “meaningful,” “independent,” “strategic,” “risk-adjusted loss,” and “outperform.”

## C3. Paper II: Beyond the Specification

The paper successfully avoids the crudest anti-specification claim, but in doing so nearly dissolves its opponent. Its strongest adversary is not waterfall. It is:

> An iterative, executable, risk-tiered specification regime in which requirements, architecture decisions, contracts, tests, hazards, assurance cases, and operational evidence co-evolve; exploration is explicitly authorized; uncertainty is recorded; and consequential releases remain governed by versioned acceptance criteria.

That position already resembles “living intent + blueprint + evidence.” Paper II must show a measurable difference, not a vocabulary difference.

The causal claim that prior completeness produces bottlenecks or false confidence is especially weak. Confounding is severe: high-risk, complex, regulated, novel, or multi-party projects are both more likely to use extensive specifications and more likely to be slow or fail. Observational correlations would not identify specification effects.

## Falsifier and test table

| Thesis/sub-thesis | Operational test | Material narrowing/rejection rule |
|---|---|---|
| Repository forecast | Prospective panel of defined organizations; classify work allocation from logs and authority records over 3–5 years. | Reject forecast for the population if agent-first adoption stays below a preregistered prevalence threshold or does not persist after controlling for sector and consequence class. |
| AF: agent-first comparative value | Cluster-randomized or stepped-wedge comparison across human-led, joint, strategically steered, and bounded-autonomous teams; identical tasks, tools, compute, tests, and release gates. | Reject for a task class if agent-first fails a preregistered non-inferiority margin on composite loss or has higher severe-event incidence. |
| AF: sparse steering | Randomize approval granularity; measure time, escaped defects, intervention success, comprehension, and severe events. | Reject if sparse steering does not reduce labor/latency or worsens safety/control beyond the margin. |
| AF: authority decomposition | Compare scalar and decomposed policies with matched privileges and training. | Reject if decomposition provides no improvement in unauthorized-action rate, containment, or recovery and increases burden. |
| AF: nested assurance | Seed faults and adversarial inputs; independently label detection; measure sensitivity, false alarms, and pairwise/common-mode error correlation. | Reject if gains disappear under equal test, token, retry, and tool budgets, or correlated miss probability exceeds the threshold. |
| AF: meaningful control | Surprise incident simulations after increasing autonomous duration/change size; test detection, explanation accuracy, veto latency, and successful recovery. | Narrow autonomy where a predefined proportion of authorized humans cannot correctly explain state or intervene within the hazard window. |
| AF: traceability architecture | Randomized incident reconstruction with and without intent–blueprint–evidence links. | Reject if it does not improve correct causal reconstruction or time-to-resolution enough to offset privacy/security and maintenance cost. |
| BS: prior-completeness bottleneck | Factorial experiment varying ex-ante coverage and permitted adaptation; measure total human/agent labor and tail loss. | Reject if higher verified prior coverage monotonically improves net outcomes or the alleged bottleneck vanishes after equal assurance. |
| BS: emergent discovery | Blind expert panel classifies discoveries as unforeseeable, foreseeable omission, or implementation error using predeclared rubric. | Narrow if most claimed discoveries are reliably foreseeable through competent requirements work. |
| BS: false confidence | Randomize specification completeness cues while holding actual quality constant; elicit calibrated defect/risk estimates. | Reject causal wording if apparent completeness does not increase miscalibration or unsafe release. |
| BS: layered alternative | Compare it with strong evolving spec-anchored practice using frozen treatment manuals. | Reject novelty if classifiers cannot distinguish treatments reliably; reject utility if layered governance has worse drift, loss, or cost. |
| BS: conformance + runtime evidence | Evaluate incremental predictive value on held-out projects and rare-event simulations. | Narrow if runtime evidence adds negligible out-of-sample discrimination or intervention benefit after specification quality. |
| BS: high-assurance boundary | Domain-stratified trials/simulations with formal obligations and unsafe-to-test hazards. | Retain specification-first wherever adaptive alternatives fail prespecified assurance or certification constraints. |

No single weighted “risk-adjusted loss” should conceal catastrophic outcomes. Report a vector of outcomes and a lexicographic rule: fatal/irreversible/legal-threshold violations first, then security and reliability, then cost and speed.

---

# D. Missing/contrary literature ledger

“Verified” below means I inspected a live original publisher, official artifact, or primary manuscript—not merely a search snippet. Three especially serious disconfirmers are marked **Counter**.

| Status | Source | Type | Exact claim supported | Transfer caveat |
|---|---|---|---|---|
| Verified | [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](https://arxiv.org/abs/2310.06770), Carlos E. Jimenez et al., 2023/ICLR 2024 | Benchmark paper | Original benchmark contains 2,294 issues from 12 Python repositories; its original best result was 1.96%. | Tests issue resolution, not architecture, release, operations, governance, or long-term maintenance. |
| Verified | [SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering](https://arxiv.org/abs/2405.15793), John Yang et al., 2024 | Peer-reviewed agent paper | Interface, commands, feedback, and guardrails affect measured task performance. | An interface ablation does not identify general agent autonomy or organizational value. |
| Verified—**Counter** | [SWE-Bench+: Enhanced Coding Benchmark for LLMs](https://arxiv.org/abs/2410.06992), Reem Aleithan et al., 2024/2026 proceedings version | Benchmark audit | Reports solution leakage and weak-test problems that can inflate test-based success. | Its manually screened subset and definitions do not automatically invalidate every SWE-bench variant. |
| Verified | [Task-Completion Time Horizons of Frontier AI Models](https://metr.org/time-horizons/), METR, continuously updated; inspected 2026-07-30 | Official evaluation artifact | Horizon is human-expert task duration at a specified success probability; current suite is self-contained and automatically scored; values above 16 hours are unreliable. | Not wall-clock safe autonomy, production reliability, or organizational speedup. |
| Verified—**Counter** | [Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity](https://metr.org/Early_2025_AI_Experienced_OS_Devs_Study-paper.pdf), Joel Becker et al./METR, 2025 | Randomized controlled trial | In 16 experienced developers and 246 familiar-repository tasks, allowing early-2025 AI increased completion time by about 19%. | Small, selected population; early-2025 tools; assistance rather than agent-first execution. Later selection problems prevented a clean current update. |
| Verified | [A Roadmap for Requirements Engineering](https://doi.org/10.1145/336512.336523), Bashar Nuseibeh and Steve Easterbrook, 2000 | Scholarly roadmap/synthesis | Requirements engineering is iterative, interleaved, human-centered, and evolutionary; goals can be tacit and conflicting. | Not a controlled comparison and not agent-era evidence. |
| Verified—**Counter** | [A Rational Design Process: How and Why to Fake It](https://doi.org/10.1109/TSE.1986.6312940), David Parnas and Paul Clements, 1986 | Analytical/experience paper | Complete rational derivation is unrealistic, but disciplined reconstructed documentation materially supports review, testing, transfer, and maintenance. | Historical and non-randomized; nevertheless directly defeats the frozen-waterfall steelman. |
| Verified—**Counter** | [seL4: Formal Verification of an OS Kernel](https://doi.org/10.1145/1629575.1629596), Gerwin Klein et al., 2009 | Formal-verification paper | Machine-checked refinement established selected implementation properties under explicit assumptions. | Exceptional high-assurance artifact; does not prove stakeholder adequacy or general cost-effectiveness. |
| Verified—**Counter** | [How Amazon Web Services Uses Formal Methods](https://doi.org/10.1145/2699417), Chris Newcombe et al., 2015 | First-party industrial report | TLA+ models exposed subtle distributed-system design defects and supported selected optimizations. | First-party cases; modeled algorithms, not complete products. |
| Verified | [Moral Crumple Zones](https://doi.org/10.17351/ests2019.260), Madeleine Clare Elish, 2019 | Peer-reviewed sociotechnical analysis | Responsibility can be misattributed to humans who have limited control over automated systems. | Cases concern other automated systems; transfer to SDLC governance is theoretical but directly relevant. |
| Verified | [Regulation (EU) 2024/1689](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689), European Parliament and Council, 2024 | Official law | High-risk systems face context-dependent record-keeping, human-oversight, risk, and governance duties. | Applicability depends on classification, role, jurisdiction, and phased dates; it is not a universal rule for coding agents. |
| Verified | [Artificial Intelligence Risk Management Framework 1.0](https://doi.org/10.6028/NIST.AI.100-1), NIST, 2023 | Official voluntary framework | Requires attention to roles, accountability, transparency, privacy, security, monitoring, and affected contexts across the lifecycle. | Voluntary and outcome-oriented; does not validate the proposed architecture. |
| Verified | [Secure Software Development Framework 1.1](https://doi.org/10.6028/NIST.SP.800-218), NIST, 2022 | Official guidance | Supports protected environments, provenance, integrity, testing, change tracking, and vulnerability response. | Controls do not prove semantic correctness and do not prescribe agent-first development. |
| Verified | [OECD Recommendation on Artificial Intelligence](https://pp.oecd.ai/en/assets/files/OECD-LEGAL-0449-en.pdf), OECD, adopted 2019; updated 2024 | Intergovernmental recommendation | Affected persons should receive useful information and be able to challenge outcomes; responsibility should track role and ability to act. | Non-binding recommendation; contestability mechanics remain context-dependent. |
| Verified | [Generative AI and Jobs: A Refined Global Index of Occupational Exposure](https://www.ilo.org/publications/generative-ai-and-jobs-refined-global-index-occupational-exposure), ILO–NASK, 2025 | Official working paper/report | Occupational exposure is substantial and transformation is more supportable than simplistic job-elimination forecasts. | Occupation-level exposure does not estimate software-team displacement or deskilling causally. |
| Verified | [Energy and AI](https://www.iea.org/reports/energy-and-ai/), International Energy Agency, 2025 | Official modeled report | Data-centre electricity use is material and projected to grow sharply; AI is a major driver with uncertain net emissions effects. | Cannot allocate general data-centre totals to this repository’s proposed workflows without measured compute and regional energy data. |
| Candidate—not yet inspected in repository | [Ironies of Automation](https://doi.org/10.1016/0005-1098(83)90046-8), Lisanne Bainbridge, 1983 | Licensed journal article | Candidate theory for degraded operator skill and difficult takeover under automation. | Licensed/full-text access must be documented before mapping exact claims. |
| Candidate—not yet inspected | [Joint Cognitive Systems](https://doi.org/10.1201/9781420005684), David Woods and Erik Hollnagel, 2006 | Licensed book | Candidate alternative to allocating work as “agent first/human second”: analyze the joint system’s adaptive control. | Licensed source; exact chapter/page support remains unverified. |
| Inaccessible/licensed | ISO/IEC/IEEE 29148:2018, ISO/IEC 42001:2023, IEC 62304, ISO 26262, DO-178C | Licensed standards | Potentially relevant requirements, governance, medical, automotive, and avionics obligations. | Metadata or summaries are insufficient. Exact normative claims require licensed clauses and jurisdiction-specific applicability analysis. |

The repository’s literature is purposive and technically centered. It does not justify language implying comprehensive coverage.

---

# E. Benchmark and methods audit

## Construct validity

SWE-bench operationalizes passing repository-derived tests for issue-resolution patches. It does not operationalize:

- correct requirements discovery;
- architectural quality;
- maintainability over subsequent changes;
- privacy or accessibility;
- safe deployment;
- incident management;
- institutional accountability;
- or long-term total cost.

METR time horizons operationalize success probability by estimated human-expert task duration on clean, self-contained, scored tasks. Duration is an index of difficulty, not time safely unattended.

## Contamination and leakage

Public issues, patches, tests, and repositories can appear in training or search-accessible material. Temporal splits reduce but do not eliminate contamination. Solution text in issues and weak tests can inflate apparent resolution. Report overlap audits, repository/date cutoffs, retrieval access, and adversarial hidden tests.

## Selection

Benchmark repositories, languages, solvable tasks, successful human patches, and automatically scoreable outcomes are selected. Production work contains poorly specified coordination, organizational history, negotiation, dependency risk, and unobservable counterfactual failures.

## Scaffold and tool budgets

Cross-system comparisons must equalize or report:

- model/version/date;
- scaffold and prompt;
- context and retrieval;
- tool and network access;
- token/compute budget;
- retries and parallel trajectories;
- test access;
- wall-clock limits;
- human setup and debugging;
- and evaluator implementation.

Otherwise the treatment is an entire system package, not “agent ability.”

## pass@k and reliability

pass@k answers whether at least one of *k* sampled attempts succeeds under a benchmark oracle. It does not estimate single-run production reliability. Best-of-many selection also hides compute and evaluator labor. Release claims should emphasize pass@1, calibrated uncertainty, repeated-run variance, failure correlation, and severe-tail probability.

## Hidden human labor

Count task authoring, environment repair, issue selection, oracle construction, prompt/scaffold engineering, trajectory selection, code review, security review, release approval, incident remediation, and benchmark curation. “Autonomous” is invalid if these inputs disappear from the denominator.

## Temporal instability

Every result needs an as-of date and frozen artifact. Current systems, task suites, APIs, inference policies, and model behavior change. METR itself reports methodology corrections and unreliability beyond the suite’s support.

## Statistical design

The proposed “matched studies” are underdesigned. Required minimum:

- preregistered treatment manuals and analysis;
- cluster randomization where collaboration causes interference;
- stratification by task novelty, consequence, reversibility, and observability;
- power analysis using realistic intraclass correlation;
- hierarchical models for developer/project/task variation;
- intent-to-treat analysis;
- blinded outcome adjudication where possible;
- correction for multiple outcomes;
- survival or count models for incidents;
- explicit handling of zero but catastrophic events;
- cost-effectiveness and non-inferiority margins;
- prospective replication on held-out organizations.

Benchmarks may establish bounded capability. They cannot establish repository-wide causality.

---

# F. Governance/accountability audit

| Issue | Present treatment | Defect and required addition |
|---|---|---|
| Authority | Seven-dimensional authority table | Add legal basis, delegation validity, conflicts, revocation, quorum, emergency succession, and standing to challenge. |
| Responsibility | Distributed in general terms | Produce a RACI-like responsibility/liability matrix for vendor, deployer, executive, product owner, control designer, operator, assurer, and data supplier. |
| Liability | “Legal duty” is mentioned | No jurisdiction, contract allocation, negligence standard, product liability, professional duty, insurance, or evidentiary-preservation analysis. |
| Affected publics | Essentially absent | Identify users, non-users, workers, customers, communities, data subjects, open-source maintainers, and downstream dependents; provide notice and representation. |
| Labor | Absent | Measure task redistribution, job quality, wage effects, surveillance, work intensification, and who performs cleanup/data/assurance labor. |
| Deskilling | Situation awareness only | Measure longitudinal skill retention, diagnosis without agents, takeover performance, apprenticeship pipelines, and organizational knowledge concentration. |
| Environmental cost | Absent | Report inference/training compute, energy, location/time-dependent carbon, water where available, retries, and embodied infrastructure boundaries. |
| Moral crumple zones | Recognized in notes, not sourced in paper | Cite Elish and prohibit assigning residual risk to a person lacking information, time, competence, resources, and enforceable control. |
| Meaningful control | Useful verbal definition | Operationalize evidence latency, comprehension accuracy, veto success, rollback success, workload, hazard window, and retaliation/incentive constraints. |
| Contestability | Absent | Add affected-person notice, explanation, independent appeal, remediation, preservation of evidence, and anti-retaliation procedures. |
| Auditability | Provenance and traces emphasized | Specify retention, tamper evidence, reproducibility, model/version identity, access controls, audit independence, and gaps caused by opaque providers. |
| Privacy | One sentence on trace sensitivity | Add minimization, purpose limitation, retention, access, deletion, cross-border transfer, secrets/PII redaction, and secondary-use restrictions. |
| Security | Least privilege and prompt injection covered | Add dependency/supply-chain attacks, poisoned repositories, credential exfiltration, evaluator compromise, rollback-path compromise, insider abuse, and incident disclosure. |

“Humans retain normative authority” is not sufficient governance. Legitimacy depends on which humans, selected by what institution, accountable to whom, with what appeal and remedy.

---

# G. Repaired wording blocks ready to paste

## Repository thesis

> `FRONTIER PROPOSITION` For defined classes of software work that are reversible, observable, and bounded by independently enforced security and assurance controls, future agent systems may perform a majority of attributable technical execution. Whether this arrangement produces better outcomes than human-led or other joint human–agent models remains an empirical question. Human and institutional authority, responsibility, and liability must be allocated according to actual knowledge, power, control, legal duty, and the rights of affected publics—not merely nominal approval.

## Paper I central thesis

> `FRONTIER PROPOSITION` This paper proposes, but does not validate, an operating model in which qualified agent systems perform most attributable execution within a prespecified task and consequence class. Eligibility requires prospectively defined thresholds for capability, severe failure, security, privacy, assurance independence, recoverability, and effective human intervention. The model should be rejected for any class in which it fails preregistered comparative criteria against human-led and other hybrid systems.

## Paper I abstract conclusion

> Existing evidence establishes only that bounded coding outcomes depend on the complete model–scaffold–tool–environment–human system and that automation can produce both speed gains and comprehension or security costs. It does not establish that agent-first delivery is safer, cheaper, more maintainable, or institutionally legitimate. We therefore present authority decomposition and living intent–blueprint–evidence links as candidate design treatments for prospective comparison, not as a demonstrated successor SDLC.

## Paper II central thesis

> `INFORMED HYPOTHESIS` In uncertain, reversible, and observable work, pursuing a prospectively complete human-authored governing representation may impose net cost or induce miscalibrated confidence when material information emerges during implementation. This claim applies only where “completeness,” “governing,” and “emergent” are operationalized and where the comparator is strong iterative, executable, spec-anchored practice rather than one-pass waterfall.

## Paper II abstract conclusion

> The literature establishes neither that specification-first governance is generally obsolete nor that layered living governance is superior. It establishes that requirements evolve and that explicit contracts and formal models can provide substantial assurance under bounded assumptions. The proposed contribution is therefore a comparative hypothesis: test whether explicitly uncertainty-preserving, continuously reconciled governance improves prespecified outcomes over strong evolving-spec practice in defined task classes.

## Repair for Paper II lines 147–149

> `FRONTIER PROPOSITION` For uncertain, reversible, and observable work, a layered governance treatment that permits authorized discovery without claiming prior completeness should be compared with strong evolving-spec practice. It should not become a default unless prospective studies show superior or non-inferior safety, security, maintainability, accountability, and total cost under equal resources.

## Repair for README “residual risk”

> Humans do not automatically “own” residual risk merely because they appear at an approval gate. Responsibility must be allocated among organizations and persons according to actual authority, knowledge, causal contribution, capacity to intervene, and applicable legal duty. No person should be treated as a risk acceptor unless the person has adequate evidence, time, competence, institutional protection, and enforceable power to refuse or reverse the action.

---

# H. Internal contradictions and unsupported validation claims

1. **Forecast versus proposition.** README lines 26–38 say the future SDLC “will be” agent-first. Paper I lines 15–21 and 167–169 call this conditional and unestablished; its map lines 49–57 expressly fails superiority claims.

2. **“Humans intervene where required” versus meaningful control.** README lines 32–36 presume intervention remains available. Paper I lines 140–146 admits evidence may arrive too late and agent speed may outrun governance. Availability of a nominal gate is not demonstrated control.

3. **“Ownership of residual risk” versus distributed responsibility.** README lines 15–22 individualize ownership. Paper I lines 132–136 and the adversarial notes lines 10–12 warn against precisely that moral-crumple-zone allocation.

4. **Paper II’s title versus actual target.** “Academic Critique of Specification-Driven Development” suggests a recognizable practice, while lines 19–27 and its source map lines 6–8 admit no representative doctrine has been established.

5. **“EVIDENCE” versus drafting gate.** Papers contain numerous `EVIDENCE` blocks, yet both maps state they are for internal drafting only and lack required pinpoints. The labels may be directionally reasonable, but they do not meet the repository’s own publication standard.

6. **Falsifiability principle versus evaluation agenda.** README lines 148–150 demands claims that can lose. Both papers admit their rejection criteria lack metrics, thresholds, task populations, severe-tail treatment, and decision rules.

7. **Validation title versus scope.** Validation-report lines 6–29 establish local link integrity, phrase counts, selected reachability, and no matches for selected retired wording. They do not validate source contents or arguments.

8. **“Identifiers verified separately.”** Validation-report line 29 does not identify the Crossref records, queried metadata, dates, or saved outputs. It is an unsupported procedural assertion.

9. **Fresh reviewer claim.** Validation-report lines 31–38 and adversarial-review-notes lines 81–96 report a reviewer and repairs but provide neither review protocol nor independently reproducible record. Treat this as internal editorial history, not external validation.

10. **Source-map completeness versus preliminary gate.** Preliminary-audit lines 62–66 says drafting may proceed because primary sources are linked and falsifiers stated; the maps and validation report simultaneously say missing pinpoints and operational falsifiers block scholarly release. This is consistent only if “drafting” is understood as private/internal drafting, which should be stated unambiguously.

11. **Public reproducibility.** Ledger lines 8–17 rely on absolute cache and `/tmp` paths unavailable to readers. Claims of two “independent” hostile audits cannot presently be reproduced.

12. **Failed OpenAlex artifact.** The JSON contains seven 429 errors and zero works. README line 362 and preliminary audit lines 15–17 characterize it correctly; it must not be counted as a search, screening attempt, or negative result.

13. **Validation snapshot instability.** The report counted eight Markdown files “before this report was created”; there are now nine. The wording is internally qualified, but the numbers are not a current repository validation result.

---

# I. Residual uncertainties and research plan

## Residual uncertainties

- No systematic search establishes the relevant specification-governance literature.
- No target corpus establishes the criticized complete-spec doctrine.
- Several important standards are licensed and were not inspected at clause level.
- No comparative evidence evaluates persistent agent-led organizations.
- No evidence estimates rare catastrophic or correlated failures at useful precision.
- Present capability is highly date-, model-, scaffold-, and budget-dependent.
- The effects on maintainability, apprenticeship, deskilling, labor distribution, privacy, liability, and environmental burden remain largely unmeasured.
- Public provenance is incomplete, and the repository has no release license or stable scholarly version.

## Minimum research plan before preprint

1. **Preregister a systematic/scoping review.** Databases, search strings, dates, inclusion rules, dual screening, disagreement resolution, quality appraisal, and a PRISMA-style flow.

2. **Build the target corpus for Paper II.** Sample academic, standards, and first-party methods. Blind-code whether each requires ex-ante completeness, how artifacts evolve, and what “primary controller” means. Report inter-rater reliability.

3. **Publish a construct dictionary.** Include units, denominators, observable indicators, thresholds, and discriminant-validity tests for agent-first, bounded work, completeness, discovery, drift, independence, meaningful control, and risk-adjusted outcomes.

4. **Preregister comparative protocols.** Freeze treatment manuals, models, scaffolds, tool budgets, human roles, analysis, effect margins, and severe-event stopping rules.

5. **Run pilot fault-injection and takeover studies.** Establish whether assurance diversity, comprehension, intervention latency, and rollback are measurable before claiming full field comparisons.

6. **Run prospective field studies.** Use shadow mode before privileged execution; independently adjudicate results; preserve negative outcomes and costs.

7. **Add governance work packages.** Legal applicability by jurisdiction; affected-public consultation; contestability and remedy; labor and deskilling measures; privacy impact assessment; threat model; and compute/energy accounting.

8. **Correct publication framing.** Keep both papers as working drafts until the source maps satisfy their own gate and hypotheses are preregistered. Rename the validation report or restrict its conclusions to repository integrity.

The present papers can motivate this program. They cannot yet support the claimed next-generation SDLC, the superiority of agent-first execution, or the displacement of strong evolving specification practice.