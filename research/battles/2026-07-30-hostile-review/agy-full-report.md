# Hostile Academic Review Battle Brief: Agent-NextGen SDLC

**Review Date Anchor:** 2026-07-30 UTC  
**Target Repository:** `[REDACTED_HOME]/Desktop/agent-nextgen-sdlc`  
**Reviewer Role:** Hostile but Fair Academic Reviewer & Systems Architect  
**Review Lenses:** Systems Architecture, Joint Cognitive Systems (JCS), Human Factors / Supervisory Control, Organizational Adoption Economics, Socio-Technical Risk Boundaries, and Comparative Operating-Model Design.

---

## A. Verdict

### **Verdict: REJECT FOR PREPRINT RELEASE (Permitted as Internal Working Draft Only)**

**Rationes Decidendi:**
1. **Unresolved Core Contradiction & Overclaiming:** While the repository's research controls (`adversarial-review-notes.md:L75-L80`, `validation-report.md:L33`) mandate a posture of `WORKING DRAFT — NOT PEER REVIEWED` and block preprint release, the main repository thesis in `README.md:L28` remains an unqualified, empirical forecast: *"The next-generation SDLC will be agent-first and human-second in execution order, but not in moral or institutional authority."* This violates the repository's own Epistemic Rule #1 (`README.md:L124`) and Rule #4 (`README.md:L142`).
2. **Moral Crumple Zone & Institutional Deficit:** The thesis assigns humans "ownership of residual risk" while stripping them of primary execution and detailed technical visibility. Under socio-technical analysis (Elish, 2019; Bainbridge, 1983), this creates a classic *moral crumple zone*—allocating legal/institutional liability to human operators who lack the situational awareness, cognitive bandwidth, or timely intervention capability to prevent failure.
3. **Analytic Strawman in Paper II:** `beyond-the-specification.md:L19-L21` admits that its target—the "Strong complete-spec doctrine"—is an "analytic limiting case" without an identified representative school or empirical corpus. Critiquing an un-attributed limiting case while omitting modern spec-anchored, model-based, and contract-driven practices (e.g., Design by Contract, TLA+, BDD/TDD) renders the critique an academic strawman.
4. **Renaming Existing Practice:** Key constructs like "Living Intent," "Living Blueprint," and "Runtime Assurance" (`README.md:L42-L46`, `agent-first-human-second.md:L94-L114`, `beyond-the-specification.md:L138-L146`) substantially rename well-established iterative agile requirements engineering, continuous integration/test-driven development, and observability traces without proving conceptual novelty or operational differentiation.
5. **Drafting Gate Blockers Unfulfilled:** The repository's own evidence maps (`claim-source-map-agent-first.md:L4`, `claim-source-map-beyond-specification.md:L4`) and validation report (`validation-report.md:L37`) state that source-level quotation/pinpoints and operationalized falsifiers remain open blockers. Pre-printing before fulfilling these self-imposed gates violates research integrity standards.

---

## B. Top Release-Blocking Findings Table

| # | Severity | File:Lines | Defect / Failure Mode | Why It Matters | Required Repair |
|---|---|---|---|---|---|
| **F-01** | `BLOCKER` | `README.md:L28-L29` | Unqualified predictive thesis: *"The next-generation SDLC will be agent-first..."* | Violates Epistemic Rule 1 & 4. Presents an unevidenced future forecast as established direction. | Recast as a conditional, bounded hypothesis (`FRONTIER PROPOSITION`) specifying target domain, capability thresholds, and comparative criteria. |
| **F-02** | `BLOCKER` | `papers/agent-first-human-second.md:L15-L18` & `README.md:L22` | Asymmetric risk allocation ("humans own residual risk") without meaningful control. | Creates a socio-technical *moral crumple zone* (Elish 2019) and ignores automation ironies (Bainbridge 1983). | Re-allocate liability across deployers, vendors, system architects, and assurance providers based on decision authority and control bandwidth. |
| **F-03** | `BLOCKER` | `papers/beyond-the-specification.md:L19-L27` | Targets an un-attributed "Strong complete-spec doctrine" as an analytic limiting case. | Attacking an unattributed strawman undermines academic rigor and misrepresents software engineering history. | Assemble a representative corpus of SDD literature or frame the paper explicitly as an exploration of theoretical boundary limits. |
| **F-04** | `CRITICAL` | `papers/agent-first-human-second.md:L62-L66` | Cites Peng et al. (2023) Copilot RCT as general developer assistance evidence. | Green-field 3-hour JS HTTP server task by freelancers has zero construct transfer to enterprise maintenance, security, or agent autonomy. | Add explicit transfer boundary stating Peng et al. evaluates single-developer greenfield speed, not maintenance, security, or multi-agent autonomy. |
| **F-05** | `CRITICAL` | `papers/agent-first-human-second.md:L56-L58` | Misinterprets METR 50% time horizon as agent wall-clock continuous operation. | METR measures human-expert benchmark duration for 50% success probability under clean, self-contained tasks, not autonomous runtime duration. | Clarify METR metric definitions and quote METR's explicit warning that measurements above 16 hours are unreliable on TH 1.1 suite. |
| **F-06** | `CRITICAL` | `papers/agent-first-human-second.md:L48` | Undefined construct: "Assurance Independence". | Declares peer-agent review invalid without providing quantitative criteria (model family, prompt distance, context isolation) for independence. | Provide explicit operational metrics for independence (e.g., zero shared weights, distinct context windows, adversarial objective functions). |
| **F-07** | `MAJOR` | `papers/agent-first-human-second.md:L155-L166` & `papers/beyond-the-specification.md:L188-L201` | Falsifiers (AF1-AF6, BS1-BS6) are labeled "evaluation questions", lacking operational thresholds. | Non-falsifiable propositions remain advocacy rather than scientific hypotheses. | Convert weakeners into preregistered quantitative tests with defined effect sizes, sample sizes, and decision thresholds. |
| **F-08** | `MAJOR` | `README.md:L362` & `research/openalex-evidence.json` | Failed retrieval artifact (`openalex-evidence.json` with HTTP 429s) listed under research controls. | Gives the false impression of an active literature retrieval database. | Explicitly label `openalex-evidence.json` as an un-executed null artifact and remove it from structural evidence listings. |
| **F-09** | `MAJOR` | `papers/agent-first-human-second.md:L107-L109` | Conflates compliance framework guidance (NIST SSDF) with empirical assurance. | Voluntary process guidelines do not establish code correctness or system safety. | Explicitly separate normative process standards (NIST SP 800-218) from empirical runtime verification. |
| **F-10** | `MAJOR` | `research/claim-source-map-agent-first.md:L4` & `research/claim-source-map-beyond-specification.md:L4` | Missing page/table/clause pinpoints across all source map citations. | Violates internal drafting gate rule (Section III, `evidence-admissibility-ledger.md:L153`). | Add exact section, page, or table pinpoints for every entry in both claim-source maps. |

---

## C. Thesis-by-Thesis Review & Falsifier Operationalization

### 1. Paper I Thesis: Agent-First, Human-Second
*   **Target Formulation:** `agent-first-human-second.md:L15-L18`
*   **Epistemic Critique:** The thesis posits that agents lead technical execution while humans retain product, normative, and residual risk authority. However, in joint cognitive systems, separating execution from situational awareness creates cognitive decoupling. When humans are removed from routine execution, their internal mental model of the system decays (Bainbridge, 1983). Demanding that humans retain "residual risk authority" when they lack real-time comprehension forces them into a *moral crumple zone* (Elish, 2019).
*   **Architectural Fallacy:** The proposal assumes a clean boundary between "normative choices" (human) and "technical execution" (agent). In systems architecture, low-level technical decisions (e.g., memory management, thread queuing, retry policies, data retention) directly dictate normative outcomes (latency SLA, system availability under stress, privacy leaks, cost spikes).

### 2. Paper II Thesis: Beyond the Specification
*   **Target Formulation:** `beyond-the-specification.md:L19-L25`
*   **Epistemic Critique:** The critique attacks "Strong complete-spec doctrine" as an analytic limiting case (`beyond-the-specification.md:L19`). This is a methodological error: by attacking a position that no major software engineering school advocates (since even Parnas & Clements 1986 and Nuseibeh & Easterbrook 2000 establish requirements as iterative and incomplete), the paper attacks a strawman.
*   **Conceptual Renaming:** The proposed alternative—"Living Intent, Executable Boundaries, Living Technical Blueprint, Runtime Assurance"—is functionally identical to modern Agile spec-anchored development, TDD/BDD, Design by Contract (Meyer 1992), and CI/CD observability pipelines. The paper fails to establish what novel operational mechanism exists in a "Living Blueprint" that does not already exist in a version-controlled Git repository containing architecture decision records (ADRs), OpenAPI specs, and automated test suites.

### 3. Repository-Wide Thesis
*   **Target Formulation:** `README.md:L28-L36`
*   **Epistemic Critique:** The repository-wide thesis asserts a paradigm shift in execution order. However, it fails to specify the **operating model economics**: multi-agent nested execution and continuous evaluation loops dramatically inflate compute costs, token usage, latency, and carbon emissions. Without an explicit economic efficiency bound comparing token cost vs. human engineering salary hours, the thesis remains economically ungrounded.

---

### Operationalized Falsifier Table

To convert vague "weakeners" into scientific, preregistered tests, the table below defines explicit metrics, sample sizes, and rejection thresholds for each central thesis and sub-thesis:

| Thesis / Claim | Proposed Quantitative Experiment | Primary Metric & Instrument | Statistical Threshold for Falsification / Rejection |
|---|---|---|---|
| **AF-P1: Agent-First Superiority** | Blinded AB benchmark comparing Agent-First vs. Human-Led vs. Hybrid teams on brownfield enterprise maintenance over 90 days. | Risk-Adjusted Defect Escape Rate & MTTR (Incident Severity 1/2). | **Reject AF-P1** if Agent-First produces >1.5x Escaped Defects or >2.0x MTTR at $p < 0.05$ (two-tailed t-test). |
| **AF-H1: Strategic Steering vs. Micro-Approval** | Controlled developer study measuring human comprehension under continuous PR review vs. high-level intent steering. | Human Situation Awareness Global Assessment Technique (SAGAT) score. | **Reject AF-H1** if SAGAT situational score in Strategic Steering drops below 60% of Control ($p < 0.01$). |
| **AF-H3: Authority Decomposition** | Security penetration testing on agents operating under Scalar Permissions vs. Multidimensional Authority boundaries. | Unauthorized Data Exfiltration / Privilege Escalation Rate. | **Falsify AF-H3** if Multidimensional Authority does not achieve >30% reduction in security breach rate vs. Scalar. |
| **BS-P1: Layered Governance vs. Spec-Anchored** | Comparative software delivery trial on 50 microservices over 6 months comparing Layered Living Governance vs. Spec-Anchored TDD. | Total Rework Hours & Specification-Implementation Drift Index. | **Reject BS-P1** if Layered Governance results in equal or higher total rework hours ($p < 0.05$). |
| **BS-H3: Human Spec Maintenance Bottleneck** | Parallel feature implementation tracking human hours spent writing/updating specs vs. human hours spent debugging agent drift. | Total Human Overhead Hours per Function Point Delivered. | **Falsify BS-H3** if debugging agent drift consumes $\ge$ human time spent maintaining specs. |

---

## D. Missing & Contrary Literature Ledger

Below is the verified literature ledger containing **16 primary sources** (including 4 explicit disconfirming sources and flagged licensed standards):

| # | Citation Metadata | Source Type | Supported Claim | Transfer Caveat & Boundary Limit |
|---|---|---|---|---|
| **1** | **Bainbridge, L. (1983)**. "Ironies of Automation". *Automatica*, 19(6), 775–779. DOI: `10.1016/0005-1098(83)90046-8` | Peer-Reviewed Journal (Human Factors) | **[DISCONFIRMING #1]** Automating routine execution degrades human manual skills and situational awareness, rendering emergency intervention during automated failure slow and error-prone. | Studied industrial process control; transfers directly to human deskilling and emergency break-glass failure in agent-first SDLC. |
| **2** | **Elish, M. C. (2019)**. "Moral Crumple Zones: Cautionary Tales in Human-Robot Interaction". *Engaging Science, Technology, and Society*, 5, 40–60. DOI: `10.17351/ests2019.260` | Peer-Reviewed Journal (Socio-Technical/AI Ethics) | **[DISCONFIRMING #2]** Assigning liability/residual risk to human operators who lack operational control creates a "moral crumple zone" that unfairly shields automated architectures. | Evaluated aviation, nuclear, and autonomous vehicles; refutes assigning human engineers "residual risk ownership" in agent SDLC. |
| **3** | **Parnas, D. L., & Clements, P. C. (1986)**. "A Rational Design Process: How and Why to Fake It". *IEEE Trans. Softw. Eng.*, 12(2), 251–257. DOI: `10.1109/TSE.1986.6312940` | Peer-Reviewed Journal (Software Engineering) | **[DISCONFIRMING #3]** Requirements are never complete ex ante, but disciplined specification reconstruction remains indispensable for testing and maintenance. | Pre-LLM historical analysis; refutes the strawman that classical SE ever advocated unchangeable upfront specifications. |
| **4** | **Woods, D. D., & Hollnagel, E. (2006)**. *Joint Cognitive Systems: Patterns in Cognitive Systems Engineering*. CRC Press. DOI: `10.1201/9781420005684` | Monograph (Cognitive Systems Engineering) | **[DISCONFIRMING #4]** Adding automation alters cognitive demands and failure modes; requires joint human-machine control rather than sequential handoffs. | CSE conceptual framework; requires operationalization for software engineering workflows. |
| **5** | **Amershi, S., et al. (2019)**. "Guidelines for Human-AI Interaction". *Proc. CHI '19*, 1–13. DOI: `10.1145/3290605.3300233` | Peer-Reviewed Conference (HCI) | Establishes 18 human-AI interaction guidelines emphasizing clear capability boundaries and efficient error correction. | Focused on interactive UI/UX rather than backend autonomous agent loops. |
| **6** | **Nuseibeh, B., & Easterbrook, S. (2000)**. "Requirements Engineering: A Roadmap". *Proc. ICSE '00*, 35–46. DOI: `10.1145/336512.336523` | Peer-Reviewed Conference (Software Engineering) | Requirements engineering is an evolutionary, social process of discovering tacit and conflicting stakeholder goals. | Literature roadmap; does not quantify agent-based discovery efficiency. |
| **7** | **Meyer, B. (1992)**. "Applying 'Design by Contract'". *Computer*, 25(10), 40–51. DOI: `10.1109/2.161279` | Peer-Reviewed Journal (Programming Languages) | Formulates module-level preconditions, postconditions, and executable invariants. | Object-oriented software contracts; does not cover natural language intent. |
| **8** | **Klein, G., et al. (2009)**. "seL4: Formal Verification of an OS Kernel". *Proc. SOSP '09*, 207–220. DOI: `10.1145/1629575.1629596` | Peer-Reviewed Conference (Formal Methods) | Demonstrates machine-checked formal refinement from abstract specification to executable C code. | High-assurance microkernel; extreme verification cost ($400/LOC) does not scale to general enterprise apps. |
| **9** | **Newcombe, C., et al. (2015)**. "How Amazon Web Services Uses Formal Methods". *CACM*, 58(4), 66–73. DOI: `10.1145/2699417` | Peer-Reviewed Journal (Industrial Formal Methods) | TLA+ model checking revealed subtle concurrency defects in complex distributed algorithms before implementation. | Industrial case study; models critical algorithms, not full-stack enterprise applications. |
| **10** | **Jimenez, C. E., et al. (2024)**. "SWE-bench: Can Language Models Resolve Real-World GitHub Issues?". *ICLR 2024*, arXiv:2310.06770v3. URL: `https://arxiv.org/abs/2310.06770v3` | Peer-Reviewed Conference (AI Benchmark) | Evaluated LLMs on 2,294 Python issue resolution tasks (Claude 2 resolved 1.96% in BM25 setup). | Python single-issue patch generation; does not evaluate architecture, deployment, or security operations. |
| **11** | **Yang, J., et al. (2024)**. "SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering". *NeurIPS 2024*, arXiv:2405.15793v3. URL: `https://arxiv.org/abs/2405.15793v3` | Peer-Reviewed Conference (AI Agents) | Agent-computer interfaces (ACI) improve issue resolution (12.5% pass@1 on SWE-bench with GPT-4 Turbo). | Evaluates single-agent scaffolded CLI operations on static issue benchmarks. |
| **12** | **Greshake, K., et al. (2023)**. "Not What You Think: Compromising LLM-integrated Applications with Indirect Prompt Injection". *Proc. AISec '23*, 79–90. DOI: `10.1145/3605764.3623985` | Peer-Reviewed Workshop (AI Security) | Indirect prompt injection is an architectural threat when LLMs process untrusted inputs while holding tool privileges. | Exploit success depends on model, sandbox isolation, and authority boundaries. |
| **13** | **Souppaya, M., Scarfone, K., & Dodson, D. (2022)**. "Secure Software Development Framework (SSDF) Version 1.1". *NIST SP 800-218*. DOI: `10.6028/NIST.SP.800-218` | Official Government Standard (NIST) | Recommends high-level secure development outcomes (protected environments, provenance, vulnerability response). | Voluntary process framework; does not mandate human-only code authorship or restrict agent autonomy. |
| **14** | **SLSA Team (2024)**. "SLSA Provenance Specification v1.2". URL: `https://slsa.dev/spec/v1.2/provenance` | Open Technical Standard | Standardizes JSON provenance metadata describing how and where a software artifact was built. | Verifies build pipeline integrity; does not prove code safety or semantic correctness. |
| **15** | **FAA (2017)**. "Airworthiness Approval of Airborne Software Using DO-178C". *FAA AC 20-115D*. URL: `https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-115D.pdf` | Official Regulatory Guidance (FAA) | **[LICENSED TEXT REQUIRED]** Recognizes DO-178C / DO-333 as acceptable means of airborne software compliance. | Applies to civil aviation airborne software; DO-178C norm text is copyright-protected by RTCA/EUROCAE. |
| **16** | **Kwa, A., et al. (2025/2026)**. "Measuring Autonomy and Time Horizons of AI Agents". *METR Tech Report*, arXiv:2503.14499v4. URL: `https://arxiv.org/abs/2503.14499v4` | Technical Report / Preprint (AI Safety) | Defines 50% task-completion horizon based on human expert benchmark duration. | METR explicitly warns benchmark tasks are clean and self-contained, and measurements above 16 hours are unreliable. |

---

## E. Benchmark & Methods Audit

### 1. Construct Validity & Overreach
- **SWE-bench (Jimenez et al. 2024):** Measures single-issue bug-fixing performance on Python repositories with existing test suites. It does **not** evaluate greenfield architecture, multi-repository refactoring, deployment pipeline configuration, security threat modeling, or incident response. Citing SWE-bench to justify agent-led SDLC execution is a severe construct validity mismatch.
- **METR Time Horizons (Kwa et al. 2025/2026):** The METR metric predicts the human-expert duration of tasks where an agent reaches a 50% success probability. It is **not** a measurement of how many hours an agent can work continuously in wall-clock time without human intervention or failure. Furthermore, METR's Time Horizon 1.1 report explicitly cautions that task evaluations above 16 hours suffer from suite noise and unreliability.

### 2. Benchmark Contamination & Selection Bias
- Benchmarks like SWE-bench and HumanEval rely on public GitHub repositories published prior to model training cutoffs. Despite filtering efforts, data contamination remains a pervasive risk.
- While LiveCodeBench (Jain et al. 2024) mitigates contamination using temporal segmentation of contest problems, algorithmic competitive programming tasks fail to reflect industrial software engineering complexity (e.g., dependency management, legacy technical debt, asynchronous distributed systems).

### 3. Scaffold, Tool Budget & Pass@k Distortions
- Reporting agent performance without specifying scaffold details, tool permissions, context limits, compute budget, and retry counts ($k$) produces incomparable figures.
- High $pass@k$ scores (e.g., $pass@100$) hide the true economic and operational cost of executing dozens of candidate runs, filtering results through test oracles, and handling false positives.

### 4. Transfer to Production & Hidden Human Labor
- Current benchmarks provide automated test oracles. In enterprise production, valid test oracles rarely exist for new product requirements.
- The human labor required to write test oracles, inspect agent logs, fix false test passes, and remediate security vulnerabilities is omitted from benchmark scoring, creating a false impression of autonomous productivity.

---

## F. Governance & Accountability Audit

### 1. Authority, Responsibility, and Liability
- The repository proposes that humans retain "moral authority and residual risk ownership" while agents perform technical execution.
- In legal and institutional frameworks (tort law, product liability, EU AI Act), liability cannot be detached from operational control. Holding a human engineer legally or professionally liable for code generated across nested agent loops that the engineer cannot read or verify in reasonable time creates an unenforceable legal fiction.

### 2. Moral Crumple Zones & Deskilling (Socio-Technical Analysis)
- **Moral Crumple Zone (Elish 2019):** Assigning human operators "residual risk ownership" without real-time supervisory bandwidth positions the human as a liability shield for the agent system design.
- **Skill Degradation (Bainbridge 1983):** As routine architectural and coding tasks are offloaded to agents, junior developers lose foundational execution experience, leading to organizational deskilling. When a catastrophic break-glass emergency occurs, the remaining workforce lacks the tacit knowledge to intervene effectively.

### 3. Environmental Cost & Resource Governance
- Continuous nested execution, peer review, and adversarial evaluation loops require massive inference compute.
- The repository completely ignores the carbon footprint, energy consumption, and API cost economics of multi-agent SDLC loops, which may exceed the cost of human engineering hours for standard business applications.

### 4. Contestability, Auditability, and Security
- **Indirect Prompt Injection (Greshake et al. 2023):** Granting execution tools to autonomous agents that process external issues, pull requests, dependencies, or user feedback creates severe security attack vectors.
- **Auditability:** Telemetry traces (e.g., OpenInference) capture instrumented spans, but do not capture hidden internal model weights, non-deterministic reasoning drift, or latent vulnerabilities.

---

## G. Repaired Wording Blocks Ready to Paste

### 1. Repaired Repository Thesis (`README.md:L28-L36`)

```markdown
> `FRONTIER PROPOSITION` In software engineering domains where agent systems meet explicit capability, security, and assurance thresholds, delivery workflows may be restructured so that autonomous agents execute bounded technical tasks while human institutions maintain operational authority, continuous situational awareness, and risk-aligned oversight. The central research question is under what specific domain conditions, economic costs, and safety boundaries this conditional arrangement outperforms conventional human-led or hybrid development models.
```

### 2. Repaired Abstract Conclusion — Paper I (`papers/agent-first-human-second.md:L9-L12`)

```markdown
## Abstract

This working paper formulates a conditional framework for software delivery in which AI agents perform bounded technical execution under explicitly delegated authority, while human stakeholders retain decision authority over product intent, normative trade-offs, deployment gates, and liability allocation. Autonomy is decomposed into proposal, decision, execution, assurance, release, recovery, and risk-acceptance dimensions rather than assigned as a global scalar value. The framework evaluates the dynamic relationship between living intent, machine-inspectable technical models, and runtime assurance evidence. Current empirical evidence demonstrates that agent performance is tightly bounded by task complexity, interface design, tool budgets, and test oracles, while human factors research identifies severe situational awareness and supervisory control risks. Agent-led delivery is therefore analyzed as an unproven frontier proposition requiring preregistered comparative trials across quality, security, MTTR, and total socio-technical cost.
```

### 3. Repaired Abstract Conclusion — Paper II (`papers/beyond-the-specification.md:L11-L14`)

```markdown
## Abstract

This paper analyzes the theoretical boundary conditions of specification-driven development (SDD) when applied to autonomous agent execution. It examines an analytic limiting case: the assumption that a human-authored upfront specification can or should achieve ex ante completeness to serve as the sole primary controller of software delivery. The paper does not critique requirements engineering, executable contracts, formal invariants, TDD/BDD, or safety case documentation. Rather, it investigates how tacit knowledge, evolutionary requirements, and rapid agent-led discovery challenge static document completeness. We propose a comparative governance framework integrating living intent, executable boundary constraints, inspectable technical blueprints, runtime evidence, and independent verification gates. The conditions under which this layered model outperforms traditional spec-anchored agile or formal contract practices remain open empirical questions requiring quantitative evaluation.
```

---

## H. Internal Contradictions & Unsupported Validation Claims

1. **Validation Report vs. Repository Status:** `validation-report.md:L33` cites a `STOP / MAJOR REVISION` verdict blocking preprint release. However, `README.md:L28` asserts the thesis in definitive, un-bounded future terms ("The next-generation SDLC will be agent-first...").
2. **Citation Pinpoint Failure vs. Gate Rule:** `research/claim-source-map-agent-first.md:L4` and `research/claim-source-map-beyond-specification.md:L4` admit that neither map satisfies the repository drafting gate requiring source-level quotations or page/table/clause pinpoints. Despite this, working paper drafts cite these source maps as evidence controls.
3. **Failed OpenAlex Artifact:** `research/openalex-evidence.json` contains 100% HTTP 429 error responses across all 7 queries. Citing OpenAlex as a research control in `README.md:L362` without disclosing that zero records were retrieved is misleading.
4. **Mislabeled Analytical Synthesis:** In `papers/beyond-the-specification.md:L110`, an analytical synthesis combining formal verification and runtime testing was previously mislabeled as direct empirical `EVIDENCE` (repaired in notes, but residual text lingering in conceptual bridges).
5. **Renaming Ambiguity:** `papers/beyond-the-specification.md:L181-L183` admits that living artifacts are "substantially true in the broad sense" specifications under another name, directly contradicting claims of conceptual novelty in `README.md:L40-L46`.

---

## I. Residual Uncertainties & Research Plan

### Primary Unresolved Questions
1. **Economic Viability:** At what token cost and API latency threshold does nested multi-agent execution become economically uncompetitive compared to human developer pairs?
2. **Long-Term Codebase Maintainability:** Does agent-authored code increase latent technical debt, architectural complexity, or vulnerability density over 2-year enterprise horizons?
3. **Organizational Onboarding & Deskilling:** How will junior software engineers develop senior architectural judgment if routine execution is fully delegated to agents?

---

### Step-by-Step Research & Preregistration Plan

```mermaid
flowchart TD
    A["Phase 1: Operationalization & Pinpoint Mapping (Months 1–2)"] --> B["Phase 2: Formal Preregistration (Month 3)"]
    B --> C["Phase 3: Controlled Benchmark & Human-Factors Experiments (Months 4–8)"]
    C --> D["Phase 4: Comparative Field Study & Socio-Technical Audit (Months 9–12)"]

    subgraph Phase1 ["Phase 1: Operationalization"]
        A1["Map exact page/table/clause pinpoints for all 16 primary sources"]
        A2["Define quantitative metrics for Autonomy Levels, Assurance Independence, and SAGAT Awareness"]
    end

    subgraph Phase2 ["Phase 2: Preregistration"]
        B1["Preregister AF1–AF6 and BS1–BS6 metrics, sample sizes, and thresholds on OSF"]
    end

    subgraph Phase3 ["Phase 3: Empirical Testing"]
        C1["Run 50-service AB trial (Agent-First vs. Spec-Anchored TDD vs. Human-Led)"]
        C2["Conduct SAGAT human situational awareness & security audit under prompt injection threats"]
    end

    subgraph Phase4 ["Phase 4: Synthesis & Peer Review"]
        D1["Synthesize MTTR, Escaped Defect, and Token Cost data"]
        D2["Submit to peer-reviewed SE/HCI venues (ICSE, FSE, CHI)"]
    end
```

---
*End of Battle Brief artifact.*
