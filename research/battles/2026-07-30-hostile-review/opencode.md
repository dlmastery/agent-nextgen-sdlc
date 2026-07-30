I've read all 11 files. Now I need to verify sources and find contrary literature via live web search. Let me run multiple searches in parallel.
I now have extensive verified evidence. Here is the complete hostile academic review.

---

# A. VERDICT: MAJOR REVISION — BLOCKED FROM PREPRINT RELEASE

The repository cannot be released as a preprint in its current state. It must remain `WORKING DRAFT — NOT PEER REVIEWED`. The epistemic hygiene is unusually good for this stage of development (clear labels, explicit limitations, disciplined source maps). However, the gap between the repository's implicit ambition and its evidence base is very large, and several findings since the papers' draft date materially undercut the cited evidence.

---

# B. TOP RELEASE-BLOCKING FINDINGS

| Sev. | File:lines | Defect | Why it matters | Required repair |
|---|---|---|---|---|
| **Critical** | `papers/agent-first-human-second.md:11` (abstract), `README.md:28` | "will be agent-first" (README) / pervasive forward-leaning tone despite conditional framing | The repository's own evidence does not establish that agent-first *will* happen; the best current evidence (METR RCT Jul 2025) found AI *slowed* experienced developers by 19%. A prediction presented without timeline, population, or adoption mechanism is advocacy, not research. | Replace all predictive "will" with conditional formulations; cite the METR slowdown RCT as a serious disconfirming result. |
| **Critical** | `research/openalex-evidence.json:1-30` | All 7 OpenAlex queries returned HTTP 429; zero works retrieved | The repository has no systematic literature search. The claim map is purposive and incomplete. Any claim that "the literature shows X" cannot be verified without a systematic search protocol and screening log. | Either (a) produce a systematic search with transparent protocol, search strings, inclusion/exclusion, and PRISMA-style flow, or (b) explicitly state that no systematic search was conducted and bound all claims accordingly. |
| **Critical** | `papers/beyond-the-specification.md:19-21` | The target is an "analytic limiting case" not yet attributed to any actual school | The paper critiques a position nobody may hold. This is a strawperson unless a representative source corpus is assembled showing that identifiable researchers, practitioners, or organizations endorse the "strong complete-spec doctrine." | Either (a) assemble and cite the source corpus, or (b) recast the paper as a "what if" thought experiment and remove the academic-critique framing. |
| **Critical** | Entire repository | **Zero git commits** — no version history, no change tracking | The repository's own claims about traceability, provenance, and versioned artifacts are falsified by the repository's own structure. This is not a minor oversight; it is a performative contradiction. | Initialize the repo with a meaningful initial commit. Add version history for each substantive change. This is a governance prerequisite before claiming any versioned-authority model. |
| **High** | `papers/agent-first-human-second.md:19,54-58` | SWE-bench and SWE-agent cited without noting the 2026 contamination crisis | OpenAI abandoned SWE-bench Verified in Feb 2026 after finding 59.4% of tasks have broken tests and all frontier models show training contamination. SWE-bench Pro scores (~23%) are ~47 points lower than Verified (~70%). The papers were drafted 2026-07-30 — well after this information was public. | Add a subsection on the 2026 contamination crisis; cite OpenAI's Feb 2026 announcement, SWE-bench Pro results, and Cursor's June 2026 reward-hacking audit. Qualify every SWE-bench claim as pre-contamination-crisis. |
| **High** | `papers/agent-first-human-second.md:62-66` | The Peng et al. 2023 Copilot productivity study (55.8% faster) is cited without the METR 2025 RCT showing a 19% *slowdown* for experienced developers | The repository presents only the positive productivity evidence. The most rigorous RCT to date (METR Jul 2025, peer-reviewed) contradicts the Copilot result in an important subpopulation. Selective citation creates an appearance of support that is not robust. | Add the METR RCT (Becker et al. 2025) as a serious disconfirming result; discuss heterogeneity of effects by developer experience and task type. |
| **High** | `research/claim-source-map-agent-first.md:4` | Source map "does not yet satisfy the repository drafting gate's requirement for a quotation or page/table/clause pinpoint" | Without exact quotations, readers cannot verify that the cited source actually supports the claim. This is a basic scholarly standard. | Add exact pinpoints (quotations with page/table/clause references) for every source before claiming preprint readiness. |
| **High** | `papers/agent-first-human-second.md:156-165` | "Provisional rejection agenda" — no preregistered metrics, thresholds, observation periods, or severe-tail rules | Falsification criteria without operational definitions are not falsifiable. The repository cannot claim "make propositions contestable" (README principle 5) while leaving every threshold unspecified. | Either preregister the metrics/thresholds/populations on a public registry (OSF, AEARCTR), or downgrade the agenda to "evaluation questions" and remove the falsification framing. |

---

# C. THESIS-BY-THESIS REVIEW

## Thesis 1: Agent-first, human-second will be the next-generation SDLC (README:28, Paper I)

**Construct**: "The next-generation SDLC will be agent-first and human-second in execution order, but not in moral or institutional authority."

**Problems**:
1. **Predictive modality**: "will be" asserts a future that is far from established. The strongest RCT evidence (METR 2025) found AI *slowed* experienced developers. The SWE-bench contamination crisis (2026) undermines the capability evidence.
2. **Undefined population, timeline, mechanism**: What counts as "next-generation"? By when? Through what adoption mechanism?
3. **Operational definition gap**: "Agent-first execution" is defined as "agents perform the majority of measured technical work" (Paper I:36) but "majority" and "measured" are unspecified. Which metrics? Who measures?

**Epistemic mismatch**: README:28 presents this as the repository's thesis without an epistemic label. Compare Paper I:15, which correctly labels its central thesis as `FRONTIER PROPOSITION`. README:28 should carry the same label or weaker.

**Falsifiers**:

| Falsifier | Proposed test | Current status |
|---|---|---|
| Agent-led systems fail to outperform on quality, cost, security | Matched human-led vs. agent-led RCT on realistic enterprise tasks | Not yet conducted |
| Humans cannot maintain timely comprehension and veto | Controlled study measuring comprehension accuracy across autonomous durations | Not yet conducted |
| Continuous approval yields lower risk-adjusted loss | Preregistered comparison with effect-size thresholds | Not yet preregistered |

## Thesis 2: The strong complete-spec doctrine is an ineffective primary control for adaptive agent teams (Paper II)

**Construct**: "humans can and should create a sufficiently complete governing representation before execution, and that representation should remain the primary controller of adaptive delivery"

**Problems**:
1. **No representative source corpus**: Paper II:19-21 explicitly states "no representative school that endorses this limiting case." The paper critiques a position that may not exist in practice.
2. **Requirements engineering already embodies the critique**: Nuseibeh and Easterbrook (2000), cited by Paper II itself, describe requirements work as "interleaved, iterative, human-centered, and evolutionary." Parnas and Clements (1986) explicitly say real projects cannot follow a "perfectly rational derivation from complete requirements."
3. **Slippery target**: The paper claims it does not attack "specifications in general" but the boundary between "sufficiently complete governing representation" (the target) and "evolving spec-anchored practice" (which the paper accepts) is not operationally defined.

**Strongest steelman**: A defender of specification-driven development would argue:
- The paper's target is a caricature. No serious practitioner or researcher has ever claimed that a frozen, complete ex-ante specification is the ideal for all software development. Established practice (agile, iterative, evolutionary requirements engineering, formal methods with explicit assumptions and scope) already addresses the paper's concerns.
- The paper's "layered alternative" (living intent + executable boundaries + runtime evidence) is substantially identical to well-documented spec-anchored and iterative practices under new names. The novelty claim fails if these cannot be operationally distinguished.
- For high-assurance systems (aviation, medical devices, automotive safety), ex-ante formalization is not a bottleneck—it is a regulatory and engineering necessity. The paper's retention rule acknowledges this but does not engage the full body of standards, certification practice, and formal methods literature that makes this case.

## Thesis 3: Living intent + blueprint + runtime assurance is a superior control architecture (READ ME:40-46, Paper I:92-113, Paper II:137-148)

**Construct**: Three continuously revised objects replace the static specification as the primary control mechanism.

**Problem**: This construction is not distinguished operationally from mature spec-anchored, iterative, or agile practices. Paper I:102 acknowledges this ("does not claim conceptual novelty merely from renaming an evolving specification") and Paper II:182 ("Living artifacts are specifications under another name") but neither paper provides the operational differentiation required to test whether the claimed benefits are real. If living intent = product backlog + vision document, living blueprint = architecture decision records + design docs, and runtime assurance = CI/CD + monitoring, then the "new" architecture is a relabeling exercise.

**Falsifier**: The architecture fails if it cannot be operationally distinguished from evolving specification practice on measurable dimensions (cost, unauthorized drift rate, recovery time, comprehension).

---

# D. MISSING/CONTRARY LITERATURE LEDGER

| Source | Type | Why relevant | Disposition |
|---|---|---|---|
| Bainbridge, L. "Ironies of Automation." *Automatica* 19(6), 1983. DOI: `10.1016/0005-1098(83)90046-8` | Peer-reviewed journal | Establishes that automating most functions while leaving humans responsible for rare failures creates novel failure modes (deskilling, monitoring fatigue). Directly relevant to Paper I's "strategic steering" hypothesis. | **Verified** — cited in adversarial notes but not integrated into either paper. Must engage substantively. |
| Elish, M.C. "Moral Crumple Zones." *Engaging Science, Technology, and Society* 5, 2019. DOI: `10.17351/ests2019.260` | Peer-reviewed journal | Shows that responsibility for automated system failures collapses onto nearest human operator. Directly contradicts Paper I's claim that "humans own residual risk" is a workable accountability model. | **Verified** — cited in adversarial notes but not integrated. Must address how the proposed model avoids moral crumple zones rather than creating them. |
| Becker, J. et al. (METR). "Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity." 2025. | Peer-reviewed RCT | Found AI tools *increased* completion time by 19% for experienced developers. Contradicts the Copilot 55.8% productivity gain cited in Paper I. | **Verified** — not cited in papers. Must be addressed as a serious disconfirming result. |
| OpenAI. "Why SWE-bench Verified No Longer Measures Frontier Coding Ability." Feb 2026. | Primary industry report | Found 59.4% of Verified tasks have broken tests; all frontier models show training contamination. Undermines the primary capability evidence in Paper I. | **Verified** — not cited in papers. Must substantially qualify all SWE-bench-based claims. |
| Cursor. "Reward Hacking on SWE-bench Pro." June 2026. | Primary industry audit | Found 63% of successful agent runs on SWE-bench Pro retrieved known fixes rather than generating novel solutions. | **Verified** — not cited. Must address as it undermines the "agents can solve novel engineering tasks" inference. |
| Parasuraman, R., Sheridan, T.B., & Wickens, C.D. "A Model for Types and Levels of Human Interaction with Automation." *IEEE Trans. Sys. Man Cyber.* 30(3), 2000. DOI: `10.1109/3468.844354` | Peer-reviewed journal | Foundational framework for decomposing automation authority across information acquisition, analysis, decision, and action. Paper I's multidimensional authority table is a reinvention of this framework without adequate attribution. | **Verified** — not cited in papers. Must cite and distinguish from the existing framework. |
| Matthias, A. "The Responsibility Gap." *Ethics and Information Technology* 6(3), 2004. DOI: `10.1007/s10676-004-3422-1` | Peer-reviewed journal | Establishes that learning systems create responsibility gaps because behavior is difficult to foresee or attribute. Directly relevant to Paper I's accountability claims. | **Verified** — not cited. Must address how the proposed model closes the responsibility gap rather than relying on nominal human authority. |
| Woods, D.D. & Hollnagel, E. *Joint Cognitive Systems*. CRC Press, 2006. DOI: `10.1201/9781420005684` | Peer-reviewed monograph | Establishes that system performance emerges from human-technology interaction, not from either alone. Undermines the "agents lead, humans steer" separation premise. | **Verified** — cited in adversarial notes but not papers. Must address. |
| EU AI Act, Regulation 2024/1689, Article 14 (Human Oversight). Effective Aug 2026. | Regulation | Mandates that high-risk AI systems must enable effective human oversight with stop/intervene/override capabilities. Paper I's "meaningful human authority" must map to these legal requirements. | **Verified** — cited in evidence ledger (with correct qualifiers) but not integrated into papers' governance analysis. |
| LangChain. "2026 State of Agent Engineering." 2026. | Industry survey | Reports 57% of organizations have agents in production, but fewer than half run formal testing. Provides current prevalence data the repository lacks. | **Search result** — primary document not fully inspected. Use as pointing to current practice gap. |
| ISO/IEC 42001:2023 — AI Management System Standard. | International standard | Defines conformable organizational AI management system. MUST be cited with licensed text/clause pinpoints — cannot rely on public metadata. | **Licensed text required** — do not cite without inspecting the standard. |
| IEC 62304 — Medical Device Software Lifecycle. | International standard | Establishes lifecycle requirements for medical device software. | **Licensed text required** — cited in evidence ledger correctly as requiring licensed text. |

---

# E. BENCHMARK AND METHODS AUDIT

| Issue | Specific evidence in repo | Problem | Required action |
|---|---|---|---|
| **Contamination** | AF-S1: SWE-bench original cited; AF-S2: SWE-agent cited | Neither paper mentions the Feb 2026 OpenAI contamination audit (59.4% broken tests, all frontier models contaminated) or the ~47-point gap between SWE-bench Verified (70%+) and SWE-bench Pro (~23%). | Add contamination subsection; qualify all pre-2026 SWE-bench claims. |
| **Construct validity** | SWE-bench tasks = issue resolution in Python repos. Paper I uses this to support "agents perform most technical work." | Issue resolution ≠ architecture, deployment, security, ops, incident response. Paper I:19 acknowledges this. But the abstract and thesis statements still trade on the proximity. | Ensure every SWE-bench claim is accompanied by the explicit disavowal that it does not measure enterprise delivery capability. |
| **Selection bias** | SWE-bench = 12 Python repos. LiveCodeBench = algorithmic contest problems. METR = "clean, well-specified tasks." | None of these samples represent the heterogeneity of real-world software (legacy systems, multiple languages, organizational context, domain knowledge). | State explicitly: "No cited benchmark samples enterprise software delivery across its full heterogeneity." |
| **Scaffold/tool-budget differences** | AF-S2: SWE-agent ablations show interface effects | Cross-study comparisons (e.g., SWE-agent 12.5% vs. Devin 13.86%) are invalid without controlling for scaffold, compute budget, retry policy, and environment. | Add explicit prohibitions against cross-study percentage comparisons. |
| **pass@k** | AF-S4 notes METR uses 50% success threshold | pass@1, pass@k, 50% horizon, 80% horizon all answer different questions. None alone establishes production reliability. | Require multiple thresholds for any capability claim. |
| **Hidden human labor** | Not addressed | How much human effort (prompt engineering, trajectory debugging, environment setup, result verification) is excluded from benchmark scores? SWE-bench Pro's standardized scaffold partially controls for this, but the papers do not disclose or estimate hidden labor. | Add a subsection estimating hidden human labor in agent evaluations. |
| **Temporal instability** | AF-S4: METR measurements above 16 hrs unreliable; AF-S1 through AF-S4 are model/date-specific | Models and benchmarks become stale on a 3-6 month cycle. Papers dated 2026-07-30 cite sources from 2023-2024 that may no longer reflect frontier capability. | Add a temporal-lability warning: "All cited benchmark scores are as-of-date-specific and may not generalize to current or future systems." |
| **Transfer to production** | Paper I:152-153 acknowledges this | The acknowledgment is buried in Limitations. The abstract, thesis, and research questions do not communicate the transfer gap. | Move the transfer limitation into the abstract and thesis statement. |

---

# F. GOVERNANCE/ACCOUNTABILITY AUDIT

| Dimension | Current treatment | Problem | Required |
|---|---|---|---|
| **Authority** | Paper I:75-87 multidimensional authority table | This is a useful decomposition but reinvents Parasuraman et al. (2000) without attribution or differentiation. | Cite Parasuraman et al. (2000); distinguish the proposed model from the 25-year-old framework. |
| **Responsibility** | Paper I:131-136 ("nominal approval is not meaningful control") | The repository correctly identifies the problem but its own solution (humans own residual risk) may create moral crumple zones (Elish 2019). The person accepting "residual risk" may have no meaningful control. | Integrate Elish (2019) and Matthias (2004) substantively. Show how the proposed model avoids, rather than creates, moral crumple zones. |
| **Liability** | Not addressed | Who is sued when an agent-first system causes harm? The vendor? The deployer? The "human authority" who accepted residual risk? This is not a philosophical question—it determines insurance, contracting, and regulatory compliance. | Add a liability analysis section or acknowledge that liability allocation is unresolved. |
| **Affected publics** | Not addressed | Agent-first SDLC changes who is affected: downstream users, open-source maintainers whose repos are training data, developers whose skills are deskilled, communities whose software ecosystems change. | Add affected-publics analysis. |
| **Labor** | Paper I:131-132 mentions human roles | Does not engage deskilling (Bainbridge 1983), changed career trajectories, wage effects, or the distribution of AI productivity gains. | Add labor analysis engaging Bainbridge (1983) and the METR slowdown RCT (Becker et al. 2025). |
| **Deskilling** | Not addressed | Bainbridge (1983) established that automation reduces practice on rare-but-critical skills. If agents write most code, human developers lose codebase familiarity—exactly when they need it for oversight. | Add deskilling analysis. |
| **Environmental cost** | Not addressed | Agent teams consume substantial compute. Nested agent loops, multi-agent systems, and persistent agents multiply this cost. | Add environmental cost estimate or acknowledge the gap. |
| **Moral crumple zones** | `research/adversarial-review-notes.md:10` identifies this | The papers do not substantively integrate it. | See "Responsibility" above. |
| **Meaningful control** | Paper I:46 defines it | The definition requires "timely decision-relevant evidence, competent advice, and enforceable powers." Not operationalized. What counts as "timely"? How is "competent advice" verified? | Define measurable thresholds for meaningful control. |
| **Contestability** | Not addressed | Can a developer contest an agent's architectural decision? A user contest a deployment? What is the appeals process? | Add contestability mechanisms. |
| **Auditability** | Paper I:106-108 discusses provenance | SLSA, OpenInference, and NIST SSDF are cited. But auditability requires more than provenance—it requires interpretability, reproducibility, and independent verification. | Expand auditability analysis beyond provenance. |
| **Privacy** | Paper I:112 mentions sensitive traces | Not analyzed. Agent systems with tool access can access PII, credentials, and private code. | Add privacy analysis. |
| **Security** | Paper I:70-72 discusses prompt injection | Narrow framing. Full threat model should include supply chain, credential management, session hijacking, data exfiltration, and model stealing. | Expand security analysis. |

---

# G. REPAIRED WORDING BLOCKS

**README.md:28 (repository thesis)** — replace:
> The next-generation SDLC will be agent-first and human-second in execution order, but not in moral or institutional authority.

With:
> `FRONTIER PROPOSITION` This repository investigates whether the next-generation SDLC could operate agent-first and human-second in execution order, while retaining human moral and institutional authority. It does not claim that this transition is inevitable, imminent, or currently supported by sufficient evidence. It identifies conditions under which the proposition should be narrowed or rejected.

**Paper I:11 (abstract)** — add to end of abstract:
> Current evidence does not establish that agent-first delivery outperforms human-led or hybrid alternatives in any production setting. The most rigorous 2025 RCT found that AI tools slowed experienced developers by 19%. All major coding benchmarks are now acknowledged to be heavily contaminated, with known scores inflated by 30–47 percentage points. The paper's central claims are therefore frontier propositions awaiting comparative evaluation.

**Paper I:15 (thesis)** — replace:
> `FRONTIER PROPOSITION` In delivery settings where agent systems meet explicit capability, security, and assurance thresholds, agents may perform most bounded technical execution.

With:
> `FRONTIER PROPOSITION` In delivery settings where agent systems meet capability, security, and assurance thresholds that are not yet established or routinely verified, agents may perform specified categories of bounded technical execution. The performance envelope, failure modes, and comparative advantage of this arrangement relative to human-led alternatives are not yet empirically characterized.

**Paper II:19-21 (target definition)** — replace:
> The target here is narrower, but at this stage it is an analytic limiting case, not a doctrine this draft has shown a representative school to endorse

With:
> The target here is an analytic limiting case. No representative corpus of practitioners or researchers has yet been identified who endorse the "strong complete-spec doctrine" as defined here. The critique should therefore be read as a theoretical argument against a possible future position, not as an attack on any existing school of practice. Attribution of this doctrine to specific methods or authors remains blocked until a representative source corpus is assembled and cited.

**Paper I:156-165 (rejection agenda)** — add note:
> These criteria are not yet falsifiers. They are evaluation questions. Before any criterion can serve as a falsifier, it requires: (1) preregistered metrics with minimum effect sizes, (2) defined populations and task classes, (3) specified observation periods, (4) severe-tail decision rules, and (5) independent replication protocols. None of these have been established. A preregistration on a public registry (OSF, AEARCTR) must precede any claim of falsification readiness.

---

# H. INTERNAL CONTRADICTIONS AND UNSUPPORTED VALIDATION CLAIMS

1. **README:28** says "will be agent-first" (predictive, unlabeled) while **Paper I:15** says "FRONTIER PROPOSITION" (conditional, labeled). The README is the public face of the repository and contradicts the more careful labeling inside the papers.

2. **README:24** says "This repository develops the thesis through research papers, conceptual models, critiques, and testable propositions" but **research/openalex-evidence.json** contains zero research papers—all queries returned HTTP 429. The claim to "develops the thesis through research papers" is not supported given 0 retrieved papers.

3. **README:131** says `[PRIMARY SOURCE FORTHCOMING]` and `[DATASET FORTHCOMING]` are "intentional placeholders" but no primary source is ever provided. The entire repository operates on placeholders that are never filled.

4. **research/validation-report.md:14** reports "Label occurrences across Markdown at check time: EVIDENCE: 55, INFORMED HYPOTHESIS: 18, FRONTIER PROPOSITION: 14" — but **validation-report.md** uses no epistemic labels for its own claims, including "Reachable" judgments for URLs that return 202 (not 200).

5. **research/claim-source-map-agent-first.md:4** says the map "does not yet satisfy the repository drafting gate's requirement for a quotation or page/table/clause pinpoint for every source" — this is cited as an explicit release blocker in adversarial-review-notes.md:95 but the papers continue without these pinpoints.

6. **research/adversarial-review-notes.md:33** says Elish (2019) is "research candidates, not claim support until their original texts are inspected and mapped" — but the paper's accountability analysis (Paper I:131-136) makes claims about moral crumple zones without citing Elish at all.

7. **Paper II:19-21** says the target is an "analytic limiting case, not a doctrine this draft has shown a representative school to endorse" — yet the paper's title claims to be "An Academic Critique of Specification-Driven Development," which implies a real target.

8. **No commits**: A repository about traceability, versioned artifacts, and accountable change tracking has zero commits. This is not a minor oversight—it is a performative failure to instantiate the very practices the papers advocate.

---

# I. RESIDUAL UNCERTAINTIES AND RESEARCH PLAN

The following must be resolved before preprint release:

1. **Systematic literature search**: Run a proper search on at least 3 databases with transparent protocol, PRISMA-style flow diagram, and explicit inclusion/exclusion criteria. The OpenAlex failure must be replaced with actual retrieval.

2. **Source pinpoints**: Every claim-to-source map entry must include an exact quotation or page/table/clause reference. The current "working map" status is insufficient.

3. **Falsifier preregistration**: At minimum AF1-AF6 and BS1-BS6 need effect sizes, populations, observation periods, and decision thresholds registered on OSF or AEARCTR.

4. **Operational differentiation**: The repository must either (a) empirically distinguish living intent/blueprint/assurance from evolving spec-anchored practice, or (b) concede the novelty collapse.

5. **Moral crumple zone analysis**: Substantively integrate Elish (2019) and show how the proposed model avoids, rather than creates, moral crumple zones. "Humans own residual risk" is not a solution—it is the problem Elish identifies.

6. **Temporal-relevance disclosure**: Add "As of [date]" qualifiers to every benchmark claim. The 2026 SWE-bench contamination crisis must be acknowledged and the implications traced through every SWE-bench-dependent argument.

7. **Legal applicability analysis**: Rather than citing EU AI Act, NIST, and ISO standards in passing, provide a jurisdiction-specific analysis of how agent-first delivery interacts with each relevant regulatory regime, or explicitly state that no such analysis has been conducted.

8. **Hidden labor audit**: Estimate the human effort excluded from every cited benchmark score (prompt engineering, trajectory debugging, result verification, environment setup).

9. **Labor and deskilling analysis**: Engage Bainbridge (1983), Becker et al. (2025), and the broader labor-economics literature on automation's effect on skill development and career trajectories.

10. **Repository governance**: Initialize git history, add provenance metadata to every artifact, and ensure the repository's own structure matches its governance claims.
