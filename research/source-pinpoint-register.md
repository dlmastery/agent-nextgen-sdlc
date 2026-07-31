# Primary-Source Pinpoint Register

**Status:** `WORKING DRAFT — NOT PEER REVIEWED — SOURCE AUDIT IN PROGRESS`
**Audit date:** 2026-07-31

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

*Measuring AI Ability to Complete Long Software Tasks*, [arXiv v4](https://arxiv.org/abs/2503.14499v4). P. 1, Abstract defines the 50%-task-completion horizon using human task duration and 50% AI success; Figure 2 caption, p. 3 says agent = model plus scaffold; §2.2, p. 4 describes skilled baseliners. P. 10, §6 says time horizon is relative to a domain, task distribution, and baseliner skill/context and is difficult to measure, especially at longer horizons or success rates near 100%. Official METR repository commit [`52d6b564…`](https://github.com/METR/eval-analysis-public/commit/52d6b564d243aeb7531f1cbdc7c33a5a2cc98aaf), 2026-01-21 UTC, immutably records “Time Horizon 1.1 Release”; [README lines 113–123](https://github.com/METR/eval-analysis-public/blob/52d6b564d243aeb7531f1cbdc7c33a5a2cc98aaf/README.md#L113-L123) describe an updated task suite. Boundary: not agent wall-clock autonomy or safe-delegation time. The live page's exact current-suite threshold remains dynamic and is not used as release-stable evidence.

### AF-S5 — Peng et al. (2023) — `QUALIFY`

*The Impact of AI on Developer Productivity*, [arXiv v1](https://arxiv.org/abs/2302.06590v1). P. 1, Abstract: JavaScript HTTP server and “55.8% faster.” P. 3: “95 professional programmers through Upwork” and random assignment. P. 2: 95% CI 21–89%. Boundary: one task; no quality, security, maintenance, or autonomy transfer.

### AF-S15 — Becker et al. (2025) — `QUALIFY`

*Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity*, [arXiv:2507.09089](https://arxiv.org/abs/2507.09089). Abstract: randomized controlled trial; 16 developers; 246 tasks in mature projects with an average of five years' prior experience; each task randomly assigned to allow or disallow early-2025 AI tools; measured completion time increased by 19% when AI was allowed despite forecast speedups. Boundary: experienced open-source maintainers, established repositories, and February–June 2025 tools; no direct transfer to 2026 autonomous systems, greenfield work, or enterprise-wide productivity.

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

### AF-S16 / BS-S16 — Christiano et al. (2017) — `QUALIFY`

*Deep Reinforcement Learning from Human Preferences*, NeurIPS 2017, [proceedings page](https://proceedings.neurips.cc/paper/2017/hash/d5e2c0adad503c91f91df240d0cd4e49-Abstract.html). PDF p. 1, Abstract: goals are defined from non-expert human preferences between pairs of trajectory segments; the reported Atari and simulated-robotics experiments provided feedback on less than 1% of agent interactions. PDF p. 2, Introduction: humans compare possible trajectories, the comparisons train a reward function, and reinforcement learning optimizes that learned function. Boundary: simulated bounded tasks; no product-taste, stakeholder-authority, privacy, software-delivery, or contested-value result.

### AF-S17 / BS-S17 — Geifman and El-Yaniv (2019) — `QUALIFY`

*SelectiveNet: A Deep Neural Network with an Integrated Reject Option*, ICML 2019, [PMLR page](https://proceedings.mlr.press/v97/geifman19a.html). PDF p. 1, Abstract and Introduction: the architecture integrates a reject option and reports improved risk–coverage trade-offs on selected classification/regression datasets. PDF p. 2, §2: a selective model returns a prediction when the selection function accepts and “don't know” when it rejects; risk can be traded against coverage. Boundary: supervised i.i.d. formulation and evaluated datasets; no governance threshold, distribution-shift guarantee, or software-agent transfer.

### AF-S18 / BS-S18 — NIST AI RMF 1.0 (2023) — `QUALIFY`

NIST AI 100-1, [official DOI](https://doi.org/10.6028/NIST.AI.100-1). Table 1, printed p. 23: GOVERN 3.2 differentiates roles and responsibilities for human–AI configurations and oversight; GOVERN 5.1–5.2 collects external feedback and incorporates adjudicated feedback into design and implementation. Printed pp. 28–29: MEASURE calls for regular operational testing, uncertainty measures, independent review, and consultation according to risk tolerance. Table 4, printed p. 32: MANAGE 4.1 includes user input, appeal, override, decommissioning, incident response, recovery, and change management. Appendix C, printed p. 41: research is still needed on whether humans are empowered and incentivized to challenge AI outputs. Boundary: voluntary, non-sector-specific risk-management guidance; no autonomous-mining prescription or comparative sparse-human evidence.

### AF-S19 / BS-S19 — W3C PROV-O (2013) — `PASS/FAIL`

W3C Recommendation, [PROV-O](https://www.w3.org/TR/prov-o/). Abstract: PROV-O expresses the PROV Data Model in OWL2 and provides classes, properties, and restrictions to represent and interchange provenance information generated in different systems and contexts. §2.1 relates entities, activities, and agents and properties for derivation, generation, use, attribution, association, and delegation. Pass for interoperable provenance representation; fail as evidence that records are complete, truthful, private, integrity-protected, or sufficient for a decision.

### AF-S20 / BS-S20 — Armstrong and Mindermann (2018) — `PASS/FAIL`

*Occam's Razor Is Insufficient to Infer the Preferences of Irrational Agents*, NeurIPS 2018, [official proceedings](https://proceedings.neurips.cc/paper_files/paper/2018/hash/d89a66c7c80a29b1bdbab0f2a1a94af8-Abstract.html). Abstract: a policy is compatible with many reward-function and planning-algorithm pairs, including degenerate pairs; simplicity alone is insufficient because the simplicity of a planning algorithm depends on the reward function and vice versa. Paper §§1–3 formalize the decomposition and no-free-lunch-style result. Pass as a formal identifiability boundary; fail as evidence that all explicit-feedback or bounded preference-learning systems are useless.

## Complete-specification doctrine corpus

The separate [doctrine corpus](./complete-spec-doctrine-corpus.md) contains five directly inspected, source-pinned records:

- **DC-S1 GitHub Spec Kit — `QUALIFY`:** commit [`09b99f35…`](https://github.com/github/spec-kit/blob/09b99f351a6bb86f23a582c06864e350cd1533b2/spec-driven.md), lines 7–15 and 49–51, supports specification-as-source and code-as-generated-output; lines 21–31 explicitly preserve incomplete starts, exploration, and feedback.
- **DC-S2 Tessl — `QUALIFY`:** commit [`b8fdff70…`](https://github.com/tesslio/spec-driven-development-tile/tree/b8fdff700a5df98386d82d29f1ef3dc783092daf), README lines 18–21 and 184–201 plus mandatory-rule lines 5–34, supports approved-spec-before-code while requiring post-implementation updates for discovered requirements.
- **DC-S3 Allegro — `QUALIFY`:** official source commit [`34ca6821…`](https://github.com/allegro/blog/blob/34ca682199377cdf9559ba11e57b859ae22f3800/_posts/2026-06-08-spec-driven-development-best-practices.md), lines 44–66, 122–131, and 183–212, supports a living single-source-of-truth position while rejecting one-shot perfection and present-day spec-as-source practice.
- **DC-S4 Piskala — `QUALIFY`:** [arXiv v1](https://arxiv.org/abs/2602.00180v1), PDF pp. 1–2, explicitly defines spec-as-source as the radical endpoint where humans edit only the specification and generated code is not manually modified. Boundary: unreviewed technical report/preprint and taxonomy, not endorsement or outcome evidence.
- **DC-S5 OMG MDA — `QUALIFY`:** official guide [`ormsc/2014-06-01`](https://www.omg.org/cgi-bin/doc?ormsc/14-06-01.pdf), printed/PDF pp. 1, 10, and 14, supports bounded model-to-artifact/executable generation while saying MDA is not all-or-nothing and not every model is suitable for execution.

## Gate result

Pinpoints are recorded for **39 of 40** mapped paper entries, plus all **5** doctrine-corpus records. **Blocked and excluded from both papers' evidence bridges:** AF-S11 only. BS-S7 and AF-S4 now use immutable arXiv/repository support; the exact live-page threshold is excluded from release-stable evidence. This advances internal drafting but does not by itself clear scholarly/preprint release.
