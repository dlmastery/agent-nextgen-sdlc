# Primary-Source Pinpoint Register

**Status:** `WORKING DRAFT — NOT PEER REVIEWED — SOURCE AUDIT IN PROGRESS`  
**Audit date:** 2026-07-30  
**Rule:** A record is release-admissible only for wording no broader than the quoted passage and stated boundary. Page numbers are printed/source page numbers unless identified as PDF pages. Quotation text was checked against downloaded primary artifacts on 2026-07-30. Dynamic pages and inaccessible papers remain blocked.

## Beyond the Specification

### BS-S1 — Nuseibeh and Easterbrook (2000) — `PASS`

- Artifact: *Requirements Engineering: A Roadmap*, ICSE 2000, pp. 35–46. [DOI](https://doi.org/10.1145/336512.336523); [primary PDF](https://www.cs.toronto.edu/~sme/papers/2000/ICSE2000.pdf).
- Pinpoints: PDF p. 1, overview: “in practice, they are actually interleaved, iterative, and may span the entire software systems development life cycle.” PDF p. 1, §2: stakeholders “may be numerous and distributed. Their goals may vary and conflict … Their goals may not be explicit or may be difficult to articulate.” PDF p. 3, §3: “Requirements change during development and evolve after a system has been in operation for some time.”
- Boundary: roadmap/synthesis, not a controlled process comparison. “Human-centered” is a synthesis, not a quoted term.

### BS-S2 / BS-S8 — Parnas and Clements (1986) — `PASS`

- Artifact: “A Rational Design Process: How and Why to Fake It,” *IEEE TSE* SE-12(2), pp. 251–257. [DOI](https://doi.org/10.1109/TSE.1986.6312940); [primary PDF](https://users.ece.utexas.edu/~perry/education/SE-Intro/fakeit.pdf).
- Pinpoints: PDF p. 1, §I: “We will never find a process that allows us to design software in a perfectly rational way.” PDF p. 2, §II: commissioners “do not know exactly what they want and are unable to tell us all that they know”; “Many of the details only become known to us as we progress in the implementation. Some of the things that we learn invalidate our design and we must backtrack”; projects “are subject to change for external reasons.” PDF p. 4, §V.A.1: a requirements document is “valuable insurance against the costs of personnel turnover” and “provides a good basis for test plan development.”
- Boundary: the authors defend disciplined reconstruction, review, and documentation; this source is not anti-specification.

### BS-S3 — Meyer (1992) — `PASS`

- Artifact: “Applying ‘Design by Contract’,” *Computer* 25(10), pp. 40–51. [DOI](https://doi.org/10.1109/2.161279); [author scan](https://se.inf.ethz.ch/~meyer/publications/computer/contract.pdf).
- Pinpoints: printed p. 42 (PDF p. 3): “The precondition expresses requirements that any call must satisfy if it is to be correct; the postcondition expresses properties that are ensured in return by the execution of the call.” Printed p. 45 (PDF p. 6): “A class invariant is a property that applies to all instances of the class, transcending particular routines.”
- Boundary: module/class obligations, not full stakeholder or environmental adequacy.

### BS-S4 — Klein et al. (2009) — `PASS`

- Artifact: “seL4: Formal Verification of an OS Kernel,” SOSP ’09, pp. 207–220. [DOI](https://doi.org/10.1145/1629575.1629596); [primary paper](https://trustworthy.systems/publications/nicta_full_text/1852.pdf).
- Pinpoints: p. 207, Abstract: “formal, machine-checked verification … from an abstract specification down to its C implementation”; the kernel “comprises 8,700 lines of C code and 600 lines of assembler.” P. 209: “Verification can never be absolute; it always must make fundamental assumptions.” P. 215: “The proof does not guarantee that the specification describes the behaviour the user expects.”
- Boundary: exceptional microkernel proof under explicit assumptions; not all desired real-world properties.

### BS-S5 — Newcombe et al. (2014/2015) — `QUALIFY`

- Artifact: “Use of Formal Methods at Amazon Web Services,” author manuscript dated 2014-09-29; related CACM article DOI [10.1145/2699417](https://doi.org/10.1145/2699417). [Manuscript](https://lamport.azurewebsites.net/tla/formal-methods-amazon.pdf).
- Pinpoints: manuscript p. 3: “we have used TLA+ on 10 large complex real-world systems” and in every case it added value by “finding subtle bugs” or supporting optimization confidence. P. 5 describes “a precise, testable model of the core system.”
- Boundary: first-party report; critical algorithms/core systems, not complete products or independent replication.

### BS-S6 — FAA AC 20-115D (2017) — `QUALIFY`

- Artifact: [FAA AC 20-115D](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-115D.pdf), 2017-07-21.
- Pinpoints: p. 1, §1.a: “an acceptable means, but not the only means” and “This AC is not mandatory and does not constitute a regulation.” P. 1, §1.b(1) recognizes DO-178C; §1.b(5) recognizes DO-333; p. 2, §1.d covers applicable supplements.
- Boundary: applicability-specific FAA guidance, not a universally binding rule.

### BS-S7 — METR time horizons — `DYNAMIC / QUALIFY`

- Artifact: [METR time-horizons page](https://metr.org/time-horizons/), page displayed “last updated May 8, 2026,” accessed 2026-07-30.
- Pinpoint: “Task distribution” / methodological text: tasks are “self-contained and well-specified, with clear success criteria that can be automatically evaluated”; the page says they are much “cleaner” than real economically valuable labor.
- Boundary and repair: use “automatically evaluated,” not “independently scored.” This dynamic page lacks a verified immutable snapshot; preserve access date and do not treat it as release-stable until archived by an official dated artifact.

### BS-S9 — Nuseibeh and Easterbrook (2000) — `PASS`

- Pinpoints: BS-S1 plus PDF p. 2, §2: “Such a system will change the activities that it supports”; PDF p. 3, §4.1: goal elicitation “is an activity that continues as development proceeds”; PDF p. 7, §9 includes continued elicitation and operational evaluation.
- Boundary: lifecycle synthesis, not a quantified causal comparison.

### BS-S10 — Méndez Fernández et al. (2016) — `PASS`

- Artifact: “Naming the Pain in Requirements Engineering,” [arXiv v1](https://arxiv.org/abs/1611.10288v1); journal DOI [10.1007/s10664-016-9451-7](https://doi.org/10.1007/s10664-016-9451-7).
- Pinpoints: PDF p. 1, Abstract: data from “228 companies working in 10 countries.” Table 9, PDF p. 17: incomplete/hidden requirements 109 (48%); customer-team communication flaws 93 (41%); moving targets 76 (33%); underspecified requirements 76 (33%).
- Boundary: respondents’ top-five critical problems; heterogeneous practitioner report, not incidence across all projects or causal evidence.

### BS-S11 — Royce (1970) — `PASS`

- Artifact: “Managing the Development of Large Software Systems,” WESCON 1970. [Primary reproduction](https://www.cs.umd.edu/class/spring2003/cmsc838p/Process/waterfall.pdf).
- Pinpoints: PDF p. 1 / reprint p. 328: “iterative relationship between successive development phases.” PDF p. 2 / reprint p. 329: the straightforward implementation is “risky and invites failure.” PDF p. 7: “STEP 3: DO IT TWICE”; PDF p. 8 recommends a pilot model.
- Boundary: historical correction; prefer “iteration between phases” to a generalized modern feedback claim.

### BS-S12 — Lehman (1980) — `BLOCKED`

- Artifact identity: “Programs, Life Cycles, and Laws of Software Evolution,” *Proceedings of the IEEE* 68(9), pp. 1060–1076. [DOI](https://doi.org/10.1109/PROC.1980.11805).
- Blocker: original substantive full text was not accessible in this audit; no exact quote/page/table was verified. Do not release the continuing-change/increasing-complexity wording from this record until the licensed/original article is inspected.

### BS-S13 / AF-S2 — Yang et al. (2024) — `QUALIFY`

- Artifact: *SWE-agent*, [arXiv v3](https://arxiv.org/abs/2405.15793v3), revised 2024-11-11.
- Pinpoints: p. 2, §2: an agent interacts by “iteratively taking actions and receiving feedback”; SWE-agent with GPT-4 Turbo “solves 12.47% of the 2,294 SWE-bench test tasks.” P. 5, §5.1 announces interface ablations; Table 3, p. 6 reports editor/search/viewer/linting variants.
- Boundary: feedback is part of the interface but lacks a clean feedback-only causal ablation; no enterprise, organization, or universal interface effect.

### BS-S14 — Shinn et al. (2023) — `QUALIFY`

- Artifact: *Reflexion*, [NeurIPS paper](https://proceedings.neurips.cc/paper_files/paper/2023/file/1b44b878bb782e6954cd888628510e90-Paper-Conference.pdf).
- Pinpoints: p. 1, Abstract: agents “reflect on task feedback signals” and maintain text “in an episodic memory buffer” for “subsequent trials.” P. 5: reflection is appended to memory; usual retained experience count is 1–3.
- Boundary: bounded benchmark trials, not durable organizational memory.

### BS-S15 — Huang et al. (2024) — `QUALIFY`

- Artifact: *AgentCoder*, [arXiv v3](https://arxiv.org/abs/2312.13010v3), 2024-05-24, marked “Preprint. Under review.”
- Pinpoints: p. 2, §1 names “the programmer agent, the test designer agent, and the test executor agent” and describes feedback/repair iterations. Table 3, p. 8 reports iteration results on HumanEval, HumanEval-ET, MBPP, and MBPP-ET.
- Boundary: unreviewed preprint, code-snippet benchmarks, generated tests are not independent assurance.

## Agent-First, Human-Second

### AF-S1 — Jimenez et al. (2024) — `QUALIFY`

- Artifact: *SWE-bench*, ICLR 2024, [arXiv v3](https://arxiv.org/abs/2310.06770v3), revised 2024-11-11.
- Pinpoints: p. 1, Abstract: “2,294 software engineering problems” across “12 popular Python repositories.” P. 2, §1: “Using a BM25 retriever, Claude 2 is only able to resolve 1.96% of the issues.” P. 5, §2.3 defines BM25 sparse retrieval.
- Boundary: historical model-plus-retrieval setup, not unassisted performance or general autonomy.

### AF-S3 — Jain et al. (2024) — `QUALIFY`

- Artifact: *LiveCodeBench*, [arXiv v2](https://arxiv.org/abs/2403.07974v2), 2024-06-06.
- Pinpoints: p. 1, Abstract: new contest problems are collected over time. P. 3, §1: problems are tagged with release dates and models are evaluated on problems after cutoff dates; the paper calls these “time-segmented evaluations.”
- Boundary: reduces some contamination risks; does not guarantee “contamination-free” evaluation and is not repository maintenance.

### AF-S4 — Kwa et al. / METR — `QUALIFY + DYNAMIC BLOCKER`

- Artifact: *Measuring AI Ability to Complete Long Software Tasks*, [arXiv v4](https://arxiv.org/abs/2503.14499v4), revised 2026-07-10.
- Pinpoints: p. 1, Abstract defines the 50%-task-completion horizon as human task duration at which AI succeeds with 50% probability; Figure 2 caption, p. 3 identifies agents as an AI model plus scaffold and fits a 50%-success logistic model; §2.2, p. 4 describes skilled human baseliners.
- Dynamic addition: [METR time-horizons page](https://metr.org/time-horizons/), accessed 2026-07-30, says tasks are self-contained/well-specified and warns chart measurements above 16 hours are unreliable with the current suite.
- Boundary: not agent wall-clock autonomy or safe-delegation time. Dynamic suite claims need an immutable official dated snapshot for release.

### AF-S5 — Peng et al. (2023) — `QUALIFY`

- Artifact: *The Impact of AI on Developer Productivity*, [arXiv v1](https://arxiv.org/abs/2302.06590v1), 2023-02-13.
- Pinpoints: p. 1, Abstract: JavaScript HTTP-server task and “55.8% faster.” P. 3, Study Design: “95 professional programmers through Upwork” and random assignment. P. 2 gives 95% CI 21–89%.
- Boundary: one bounded task; no general quality, security, maintenance, or autonomy inference.

### AF-S6 — Barke et al. (2022/2023) — `QUALIFY`

- Artifact: *Grounded Copilot*, [arXiv v3](https://arxiv.org/abs/2206.15000v3); [DOI](https://doi.org/10.1145/3586030).
- Pinpoint: p. 1, Abstract reports observations of 20 participants and defines “acceleration mode” and “exploration mode.”
- Boundary: small qualitative early-inline-assistant study, not autonomous repository agents.

### AF-S7 — Vaithilingam et al. (2022) — `QUALIFY`

- Artifact: *Expectation vs. Experience*, [DOI](https://doi.org/10.1145/3491101.3519665); [author PDF](https://glassmanlab.seas.harvard.edu/papers/copilot_lbw_chi22.pdf).
- Pinpoint: p. 1, Abstract: within-subjects study with 24 participants; Copilot “did not necessarily improve the task completion time or success rate”; participants had difficulty “understanding, editing, and debugging” generated snippets.
- Boundary: early Copilot and bounded Python tasks; no universal comprehension tax.

### AF-S8 — Perry et al. (2023) — `QUALIFY`

- Artifact: *Do Users Write More Insecure Code with AI Assistants?*, [arXiv v3](https://arxiv.org/abs/2211.03622v3); [DOI](https://doi.org/10.1145/3576915.3623157).
- Pinpoints: p. 1, §1: 47 participants and five security-related programming tasks. P. 1, Abstract: assisted participants wrote “significantly less secure code” and were “more likely to believe they wrote secure code.” §1 notes insecure solutions more often in four of five tasks.
- Boundary: task-level differences were not uniform; historical Codex-based treatment, not current prevalence or isolated automation bias.

### AF-S9 — Buçinca et al. (2021) — `QUALIFY`

- Artifact: *To Trust or to Think*, [arXiv v1](https://arxiv.org/abs/2102.09692v1); [DOI](https://doi.org/10.1145/3449287).
- Pinpoint: p. 1, Abstract: experiment N=199; cognitive forcing “significantly reduced overreliance” against simple explainable-AI designs; designs reducing overreliance most had the “least favorable subjective ratings”; benefit varied with Need for Cognition. §7, p. 17 discusses usability cost.
- Boundary: general decision tasks, not software engineering.

### AF-S10 — Greshake et al. (2023) — `PASS/QUALIFY`

- Artifact: *Not What You’ve Signed Up For*, [arXiv v2](https://arxiv.org/abs/2302.12173v2); [DOI](https://doi.org/10.1145/3605764.3623985).
- Pinpoint: p. 1, Abstract: indirect prompt injection permits remote exploitation through prompts in retrieved data; processing can “control how and if other APIs are called.” Figure 1, p. 1 describes attacker prompts in retrieved sources.
- Boundary: passes for attack-class existence, not prevalence or universal exploitability.

### AF-S11 — Seto et al. (1998) — `BLOCKED`

- Artifact identity: “The Simplex Architecture for Safe Online Control System Upgrades,” ACC 1998, vol. 6, pp. 3504–3508. [DOI](https://doi.org/10.1109/ACC.1998.703255).
- Blocker: substantive primary text could not be inspected through available access. Do not attach an exact quote or release the controller-transfer claim from this record until pp. 3504–3508 are inspected.

### AF-S12 — NIST SP 800-218 (2022) — `PASS`

- Artifact: [NIST SP 800-218 PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf); [DOI](https://doi.org/10.6028/NIST.SP.800-218).
- Pinpoints: Table 1, p. 9, PS.1/PS.1.1 protects code and tracks changes; p. 10, PS.2 verifies release integrity and PS.3.2 covers provenance; pp. 13–14, PW.7 covers code review/analysis; p. 16, RV.1 covers ongoing vulnerability identification and response. Executive Summary p. vi says SSDF focuses on outcomes; authority page notes voluntary nongovernmental use.
- Boundary: outcome-oriented voluntary guidance; not a guarantee or human-only authorship requirement.

### AF-S13 — OpenInference — `QUALIFY`

- Artifact: specification commit [`a1392c50…`](https://github.com/Arize-ai/openinference/tree/a1392c50d2d5b20fb805c195fb6006c80d5a6106/spec), 2026-07-25.
- Pinpoints: [`spec/README.md`](https://github.com/Arize-ai/openinference/blob/a1392c50d2d5b20fb805c195fb6006c80d5a6106/spec/README.md), opening paragraph and “Data Model” / “Span Kinds,” describes OpenTelemetry conventions for LLM, agent, tool, and retrieval work. [`spec/traces.md`](https://github.com/Arize-ai/openinference/blob/a1392c50d2d5b20fb805c195fb6006c80d5a6106/spec/traces.md), “Span Kind,” enumerates Chain, Retriever, Reranker, LLM, Embedding, Agent, Tool, Guardrail, Evaluator, and Prompt.
- Boundary: instrumented/exposed traces only; not hidden reasoning, complete provenance, or assurance.

### AF-S14 — SLSA v1.2 — `PASS/FAIL`

- Artifact: [SLSA provenance v1.2](https://slsa.dev/spec/v1.2/provenance); [versioned source](https://github.com/slsa-framework/slsa/blob/19e4e2f005f871270c4f555fc47afecfb37f3efe/docs/spec/v1.2/provenance.md).
- Pinpoint: opening paragraph defines provenance as verifiable information describing “where, when, and how something was produced.”
- Boundary: pass for production provenance; fail as proof of semantic correctness or safe behavior.

## Gate result

- Exact primary-source pinpoints are recorded for **27 of 29** map entries, with duplicated sources cross-referenced.
- **Blocked:** BS-S12 (Lehman full text) and AF-S11 (Simplex full text).
- **Dynamic-source qualification:** BS-S7 and part of AF-S4 need immutable official snapshots for release-grade stability.
- The register advances the internal drafting gate but does **not** clear scholarly/preprint release while blocked or dynamic records remain material to draft claims.
