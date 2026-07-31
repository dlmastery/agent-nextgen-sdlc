# Claim-to-Source Map: Agent-First, Human-Second

**Version and access date:** 2026-07-31
**Status:** `WORKING DRAFT — NOT PEER REVIEWED`. This is a purposive evidence map, not a systematic review. Exact quotation/page/table/clause records are in the [pinpoint register](./source-pinpoint-register.md). Nineteen of twenty entries have verified pinpoints; AF-S11 remains blocked and is excluded from the argument bridge. AF-S4 now uses immutable arXiv and official repository records rather than the live-page threshold claim. This is not release clearance.

**Evaluation control:** The [operational protocol](./preregistration-evaluation-protocol.md) defines AF1–AF7 populations, comparators, metrics, threshold fields, observation periods, severe-tail rules, and decisions. Numerical fields must be frozen per task stratum before data collection.

## Use rule

`PASS` permits only the bounded claim shown. `QUALIFY` requires the stated transfer limit. `BLOCKED` excludes a source pending inspection. `DYNAMIC` excludes changing wording from release-stable support. `FAIL` blocks the broader claim. Each row uses one admissibility status; narrower support and prohibited overreach are separated. A citation supports a direct observation, not every inference placed beside it.

## Capability and evaluation

| ID | Status | Epistemic label and bounded claim | Primary source | Scope / prohibited overreach |
|---|---|---|---|---|
| AF-S1 | `QUALIFY` | `EVIDENCE` Original SWE-bench contained 2,294 issue-resolution tasks from 12 Python repositories; Claude 2 resolved 1.96% in the reported BM25-retrieval setup. | Jimenez et al., ICLR 2024, [arXiv v3](https://arxiv.org/abs/2310.06770v3), [OpenReview](https://openreview.net/forum?id=VTF8yNQM66) | Historical model and scaffold; not general SDLC autonomy or “unassisted” performance. |
| AF-S2 | `QUALIFY` | `EVIDENCE` In the reported original SWE-bench setup, SWE-agent with GPT-4 Turbo achieved about 12.5% pass@1, and interface ablations showed that commands, feedback, and guardrails affected performance. | Yang et al., NeurIPS 2024, [arXiv v3](https://arxiv.org/abs/2405.15793v3) | Does not establish enterprise autonomy, persistent teams, or a universal interface effect size. |
| AF-S3 | `QUALIFY` | `EVIDENCE` LiveCodeBench used newly published contest problems and temporal segmentation to reduce some risks of static benchmark contamination. | Jain et al., [arXiv v2](https://arxiv.org/abs/2403.07974v2), [official benchmark](https://livecodebench.github.io/) | Algorithmic tasks are not repository maintenance; “contamination-free” is not an absolute guarantee. |
| AF-S4 | `QUALIFY` | `EVIDENCE` METR defines a 50% task-completion horizon against human-expert task duration, not agent wall-clock autonomy; the metric is relative to a domain, task distribution, and baseliner skill/context and is harder to measure at longer horizons. | Kwa et al., [arXiv v4](https://arxiv.org/abs/2503.14499v4), pp. 1, 3–4, 10; official [Time Horizon 1.1 release commit](https://github.com/METR/eval-analysis-public/commit/52d6b564d243aeb7531f1cbdc7c33a5a2cc98aaf) | Model/scaffold/date/task-suite specific. The exact live-page threshold is dynamic and not used as release-stable evidence; do not infer safe delegation or a failure mechanism. |

## Human performance and trust

| ID | Status | Epistemic label and bounded claim | Primary source | Scope / prohibited overreach |
|---|---|---|---|---|
| AF-S5 | `QUALIFY` | `EVIDENCE` In a randomized study of 95 professional programmers recruited through Upwork, Copilot users completed one bounded JavaScript HTTP-server task 55.8% faster. | Peng et al., [arXiv v1](https://arxiv.org/abs/2302.06590v1) | One greenfield task; no general quality, security, maintenance, or agent-first conclusion. |
| AF-S15 | `QUALIFY` | `EVIDENCE` In a randomized controlled trial, 16 experienced open-source developers completed 246 tasks in mature repositories; allowing early-2025 AI tools increased measured completion time by 19%, despite expected speedups. | Becker et al., [arXiv:2507.09089](https://arxiv.org/abs/2507.09089) | Experienced maintainers, established repositories, and February–June 2025 tools; no direct transfer to 2026 autonomous systems, greenfield work, or enterprise-wide productivity. |
| AF-S6 | `QUALIFY` | `EVIDENCE` A 20-participant study observed acceleration and exploration modes in early Copilot use. | Barke, James, and Polikarpova, [DOI](https://doi.org/10.1145/3586030), [arXiv v3](https://arxiv.org/abs/2206.15000v3) | Qualitative, small-sample inline-assistant study; not autonomous repository agents. |
| AF-S7 | `QUALIFY` | `EVIDENCE` In a 24-participant early-Copilot study, access did not necessarily improve completion time or success, and users had difficulty understanding and debugging suggestions. | Vaithilingam, Zhang, and Glassman, [DOI](https://doi.org/10.1145/3491101.3519665) | Does not establish a universal comprehension tax or current-agent performance. |
| AF-S8 | `QUALIFY` | `EVIDENCE` In a 47-participant study on five security tasks, users of a Codex-based assistant produced less-secure solutions overall and were more likely to believe their code was secure. | Perry et al., [DOI](https://doi.org/10.1145/3576915.3623157), [arXiv v3](https://arxiv.org/abs/2211.03622v3) | Older model and bounded tasks; does not isolate automation bias or estimate current prevalence. |
| AF-S9 | `QUALIFY` | `EVIDENCE` In a 199-participant experiment, cognitive-forcing interfaces reduced overreliance relative to simpler explanation designs, with usability and participant-heterogeneity trade-offs. | Buçinca, Malaya, and Gajos, [DOI](https://doi.org/10.1145/3449287), [arXiv](https://arxiv.org/abs/2102.09692v1) | General decision tasks, not software engineering; approval friction is not automatically beneficial. |

## Assurance, security, and control

| ID | Status | Epistemic label and bounded claim | Primary source | Scope / prohibited overreach |
|---|---|---|---|---|
| AF-S10 | `QUALIFY` | `EVIDENCE` Indirect prompt injection is an architectural attack class in which attacker-controlled content can influence an LLM-integrated application and, where tools or privileges exist, induce consequential actions. | Greshake et al., [DOI](https://doi.org/10.1145/3605764.3623985), [arXiv](https://arxiv.org/abs/2302.12173) | Threat existence is supported; current prevalence and universal exploitability are not. |
| AF-S11 | `BLOCKED` | No substantive controller-separation wording is admissible until the primary full text is inspected. | Seto et al., [DOI](https://doi.org/10.1109/ACC.1998.703255); pinpoint register AF-S11 | Metadata only was verified. Software-agent transfer would remain an `INFORMED HYPOTHESIS`. |
| AF-S12 | `PASS` | `EVIDENCE` NIST SSDF 1.1 recommends protected environments, release integrity, provenance, change tracking, security testing, and vulnerability response. | Souppaya, Scarfone, and Dodson, [DOI](https://doi.org/10.6028/NIST.SP.800-218), [NIST](https://csrc.nist.gov/pubs/sp/800/218/final) | Voluntary, outcome-oriented guidance; no human-only authorship rule and no guarantee of security. |
| AF-S13 | `QUALIFY` | `EVIDENCE` OpenInference specifies OpenTelemetry-compatible conventions for observable LLM, agent, tool, retrieval, message, output, and related spans. | [Specification](https://arize-ai.github.io/openinference/spec/), [inspected commit](https://github.com/Arize-ai/openinference/tree/a1392c50d2d5b20fb805c195fb6006c80d5a6106/spec) | Instrumented/exposed data only; not complete reasoning, provenance, or assurance. |
| AF-S14 | `PASS` | `EVIDENCE` SLSA v1.2 provenance describes where, when, and how an artifact was produced. | [SLSA provenance v1.2](https://slsa.dev/spec/v1.2/provenance) | Supports artifact provenance only; it does not prove semantic correctness or safe behavior. |

## Mining, preference, abstention, feedback, and provenance

| ID | Status | Epistemic label and bounded claim | Primary source | Scope / prohibited overreach |
|---|---|---|---|---|
| AF-S16 | `QUALIFY` | `EVIDENCE` In bounded Atari and simulated-robotics experiments, pairwise human trajectory comparisons trained reward models with feedback on less than 1% of agent interactions. | Christiano et al., NeurIPS 2017, [paper](https://proceedings.neurips.cc/paper/2017/hash/d5e2c0adad503c91f91df240d0cd4e49-Abstract.html) | Does not establish reliable product taste, contested values, organizational legitimacy, software-delivery transfer, or permission to profile users. |
| AF-S17 | `QUALIFY` | `EVIDENCE` SelectiveNet integrates a reject option and evaluates a risk–coverage trade-off in bounded supervised classification and regression datasets. | Geifman and El-Yaniv, ICML 2019, [PMLR](https://proceedings.mlr.press/v97/geifman19a.html) | Does not validate confidence, abstention, or escalation thresholds for agent governance or distribution shift. |
| AF-S18 | `QUALIFY` | `EVIDENCE` NIST AI RMF 1.0 recommends documented human–AI roles, external feedback, regular assessment, post-deployment monitoring, appeal, override, recovery, and change management. | NIST AI 100-1, [DOI](https://doi.org/10.6028/NIST.AI.100-1) | Voluntary risk-management guidance; it neither prescribes autonomous mining nor demonstrates sparse-human superiority. |
| AF-S19 | `PASS` | `EVIDENCE` W3C PROV-O supplies classes and properties for representing and interchanging provenance across systems and contexts. | W3C Recommendation, [PROV-O](https://www.w3.org/TR/prov-o/) | Representation does not guarantee truthful, complete, private, integrity-protected, or decision-sufficient evidence. |
| AF-S20 | `PASS` | `EVIDENCE` Observed behavior does not in general identify a unique reward function separately from assumptions about the agent's planning algorithm; simplicity alone can select degenerate explanations. | Armstrong and Mindermann, NeurIPS 2018, [paper](https://proceedings.neurips.cc/paper_files/paper/2018/hash/d89a66c7c80a29b1bdbab0f2a1a94af8-Abstract.html) | Formal identifiability result under the paper's model; it does not prove all practical preference learning is useless, but it blocks treating behavior as self-authenticating intent. |

## Inferences and propositions

| ID | Label | Claim | Motivating sources | Falsifier / weakener |
|---|---|---|---|---|
| AF-H1 | `INFORMED HYPOTHESIS` | Sparse strategic steering may outperform continuous micro-approval when actions are bounded, observable, reversible, and independently checked. | Design synthesis. AF-S5–S9 and AF-S15 motivate attention to mixed productivity, comprehension, confidence, and forcing-function trade-offs; AF-S10 and AF-S12–S14 motivate constraints and evidence. AF-S11 is excluded. No mapped study compares the operating models. | Matched studies show continuous approval produces lower risk-adjusted loss without prohibitive latency. |
| AF-H2 | `INFORMED HYPOTHESIS` | Human recovery may degrade as autonomous duration and change size increase unless awareness is actively maintained. | AF-S6–S9; adjacent supervisory-control theory remains transfer evidence | Controlled studies find stable comprehension and recovery across increased autonomous work. |
| AF-H3 | `INFORMED HYPOTHESIS` | Separating proposal, decision, execution, assurance, release, recovery, and risk acceptance may control failures better than a scalar autonomy level. | Design synthesis. AF-S10 motivates privilege-sensitive threat modeling; AF-S12–S14 motivate distinct protection, provenance, and observability functions. AF-S11 is blocked and excluded. No mapped study tests the decomposition. | Scalar policies match or exceed safety and operability with lower complexity. |
| AF-H4 | `INFORMED HYPOTHESIS` | A provenance-bearing mining fabric may reduce routine human research, specification, review, and coordination burden while preserving protected outcomes when it abstains at registered authority, privacy, confidence, consequence, and reversibility boundaries. | AF-S16 motivates sparse preference elicitation in a bounded non-software setting; AF-S17 motivates measured reject options; AF-S18 motivates lifecycle feedback and override; AF-S19 supports provenance representation; AF-S20 establishes an identifiability limit for behavioral preference inference. None tests the combined architecture. | Full-cost studies show no material burden reduction or discovery gain, or show worse privacy, security, omission, normative-drift, correction, control, severe-tail, or recovery outcomes. |
| AF-P1 | `FRONTIER PROPOSITION` | Agents may become primary bounded technical executors while legitimate human institutions retain normative and residual-risk authority. | All admissible entries in the map; AF-S11 excluded; no direct comparative proof | Agent-led systems fail to outperform matched human-led/hybrid systems on cost, quality, security, maintenance, recovery, informed control, or common-mode escape under equal tools, tests, and compute. |
| AF-P2 | `FRONTIER PROPOSITION` | Living intent, inspectable blueprints, and runtime assurance should become a traceable control architecture for high-autonomy delivery. | AF-S10 and AF-S12–S14 plus design synthesis; AF-S11 excluded | The architecture adds bureaucracy without improving assumption-drift detection, containment, attribution, or outcomes; evaluator gaming, deceptive telemetry, or shared-context failures defeat assurance claims. |
| AF-P3 | `FRONTIER PROPOSITION` | Authorized autonomous mining should perform routine discovery and synthesis before requesting sparse, decision-shaped human intervention. | AF-S16–S20 establish only adjacent mechanisms and one preference-identifiability limit; the [control plane](./autonomous-mining-control-plane.md) is a design synthesis. | Agents require equivalent or greater open-ended human reconstruction, covertly profile people, cannot calibrate abstention, or produce materially worse protected outcomes. |

## Explicitly failed claims

- Present agents reliably support L5/L6 enterprise delivery.
- Benchmark success establishes architecture, deployment, security, or long-term ownership capability.
- A 50% METR horizon is a production reliability threshold.
- Peer-agent review is independent by default.
- Telemetry captures complete internal reasoning.
- Provenance proves safety.
- Existing evidence shows agent-first delivery is superior overall.
- Sparse comparisons establish reliable product taste or legitimate authority.
- A confidence score alone defines a safe human-escalation threshold.
- Provenance records make mined evidence true, complete, private, or manipulation-resistant.
- Autonomous mining has been shown to reduce human dependence in persistent software-delivery organizations.
