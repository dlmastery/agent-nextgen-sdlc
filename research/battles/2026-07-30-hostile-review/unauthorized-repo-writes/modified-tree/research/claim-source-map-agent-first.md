# Claim-to-Source Map: Agent-First, Human-Second

**Version and access date:** 2026-07-30  
**Status:** Working evidence map; not a systematic review; not peer reviewed. Exact quotation/page/table/clause records are maintained in the [primary-source pinpoint register](./source-pinpoint-register.md). Pinpoints are verified for 13 of 14 distinct entries; AF-S11 remains blocked for inaccessible substantive full text, and AF-S4 retains a dynamic-source qualification. This remains an internal draft, not a release clearance.

**Evaluation control:** The [operational preregistration and evaluation protocol](./preregistration-evaluation-protocol.md) defines populations, comparators, metrics, thresholds, observation periods, severe-tail rules, and claim-level decisions for AF1–AF6. Numerical threshold fields remain to be frozen for each confirmatory task stratum before data collection.

## Use rule

`PASS` permits only the bounded claim shown. `QUALIFY` requires the stated transfer limit. `FAIL` blocks the broader claim. A citation supports a direct observation, not every inference placed beside it.

## Capability and evaluation

| ID | Status | Epistemic label and bounded claim | Primary source | Scope / prohibited overreach |
|---|---|---|---|---|
| AF-S1 | `QUALIFY` | `EVIDENCE` Original SWE-bench contained 2,294 issue-resolution tasks from 12 Python repositories; Claude 2 resolved 1.96% in the reported BM25-retrieval setup. | Jimenez et al., ICLR 2024, [arXiv v3](https://arxiv.org/abs/2310.06770v3), [OpenReview](https://openreview.net/forum?id=VTF8yNQM66) | Historical model and scaffold; not general SDLC autonomy or “unassisted” performance. |
| AF-S2 | `QUALIFY` | `EVIDENCE` In the reported original SWE-bench setup, SWE-agent with GPT-4 Turbo achieved about 12.5% pass@1, and interface ablations showed that commands, feedback, and guardrails affected performance. | Yang et al., NeurIPS 2024, [arXiv v3](https://arxiv.org/abs/2405.15793v3) | Does not establish enterprise autonomy, persistent teams, or a universal interface effect size. |
| AF-S3 | `QUALIFY` | `EVIDENCE` LiveCodeBench used newly published contest problems and temporal segmentation to reduce some risks of static benchmark contamination. | Jain et al., [arXiv v2](https://arxiv.org/abs/2403.07974v2), [official benchmark](https://livecodebench.github.io/) | Algorithmic tasks are not repository maintenance; “contamination-free” is not an absolute guarantee. |
| AF-S4 | `QUALIFY` | `EVIDENCE` METR defines a 50% task-completion horizon against human-expert task duration, not agent wall-clock autonomy; the current suite emphasizes self-contained, well-specified tasks. | Kwa et al., [arXiv v4](https://arxiv.org/abs/2503.14499v4); [METR current page](https://metr.org/time-horizons/); [TH 1.1](https://metr.org/blog/2026-1-29-time-horizon-1-1/) | Model/scaffold/date specific; METR warns current measurements above 16 hours are unreliable. Do not infer safe delegation or a failure mechanism. |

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
| AF-S11 | `BLOCKED` | The familiar Simplex controller-separation description is not release-admissible from this map until the original substantive text is inspected. | Seto et al., [DOI](https://doi.org/10.1109/ACC.1998.703255); pinpoint register AF-S11 | Publisher metadata was verified, but no exact substantive quotation was accessible. Transfer to software-agent release or operations would remain an `INFORMED HYPOTHESIS` even after source verification. |
| AF-S12 | `PASS` | `EVIDENCE` NIST SSDF 1.1 recommends protected environments, release integrity, provenance, change tracking, security testing, and vulnerability response. | Souppaya, Scarfone, and Dodson, [DOI](https://doi.org/10.6028/NIST.SP.800-218), [NIST](https://csrc.nist.gov/pubs/sp/800/218/final) | Voluntary, outcome-oriented guidance; no human-only authorship rule and no guarantee of security. |
| AF-S13 | `QUALIFY` | `EVIDENCE` OpenInference specifies OpenTelemetry-compatible conventions for observable LLM, agent, tool, retrieval, message, output, and related spans. | [Specification](https://arize-ai.github.io/openinference/spec/), [inspected commit](https://github.com/Arize-ai/openinference/tree/a1392c50d2d5b20fb805c195fb6006c80d5a6106/spec) | Instrumented/exposed data only; not complete reasoning, provenance, or assurance. |
| AF-S14 | `PASS/FAIL` | `EVIDENCE` SLSA v1.2 provenance describes where, when, and how an artifact was produced. | [SLSA provenance v1.2](https://slsa.dev/spec/v1.2/provenance) | Pass for artifact provenance; fail as proof of semantic correctness or safe behavior. |

## Inferences and propositions

| ID | Label | Claim | Motivating sources | Falsifier / weakener |
|---|---|---|---|---|
| AF-H1 | `INFORMED HYPOTHESIS` | Sparse strategic steering may outperform continuous micro-approval when actions are bounded, observable, reversible, and independently checked. | Design synthesis. AF-S5–S9 motivate attention to productivity, comprehension, confidence, and forcing-function trade-offs; AF-S10–S14 motivate constraints and evidence. No mapped study compares the operating models. | Matched studies show continuous approval produces lower risk-adjusted loss without prohibitive latency. |
| AF-H2 | `INFORMED HYPOTHESIS` | Human recovery may degrade as autonomous duration and change size increase unless awareness is actively maintained. | AF-S6–S9; adjacent supervisory-control theory remains transfer evidence | Controlled studies find stable comprehension and recovery across increased autonomous work. |
| AF-H3 | `INFORMED HYPOTHESIS` | Separating proposal, decision, execution, assurance, release, recovery, and risk acceptance may control failures better than a scalar autonomy level. | Design synthesis. AF-S10 motivates privilege-sensitive threat modeling; AF-S11 motivates controller/fallback separation by analogy; AF-S12–S14 motivate distinct protection, provenance, and observability functions. No mapped study tests the decomposition. | Scalar policies match or exceed safety and operability with lower complexity. |
| AF-P1 | `FRONTIER PROPOSITION` | Agents may become primary bounded technical executors while legitimate human institutions retain normative and residual-risk authority. | Entire map, but no direct comparative proof | Agent-led systems fail to outperform matched human-led/hybrid systems on cost, quality, security, maintenance, recovery, and informed control. |
| AF-P2 | `FRONTIER PROPOSITION` | Living intent, inspectable blueprints, and runtime assurance should become a traceable control architecture for high-autonomy delivery. | AF-S10–S14 plus design synthesis | The architecture adds bureaucracy without improving assumption-drift detection, containment, attribution, or outcomes. |

## Explicitly failed claims

- Present agents reliably support L5/L6 enterprise delivery.
- Benchmark success establishes architecture, deployment, security, or long-term ownership capability.
- A 50% METR horizon is a production reliability threshold.
- Peer-agent review is independent by default.
- Telemetry captures complete internal reasoning.
- Provenance proves safety.
- Existing evidence shows agent-first delivery is superior overall.
