I'll start by reading the remaining context and the research files to build the dossier.

Now I have the complete context. Let me conduct live web research on the governance/accountability/law/labor dimensions that form my distinct lead lens.

I now have sufficient material. Let me produce the complete A–J dossier.

---

`CONTEXT_SHA256 dcb415b61be7689c4a7e65369b655aa445f0fd32f2547ff14db12005e7ce12e1`

---

# HOSTILE ACADEMIC REVIEW — GOVERNANCE, ACCOUNTABILITY, LAW & LABOR LENS

---

## A. VERDICT

**`STOP — MAJOR REVISION REQUIRED BEFORE ANY RELEASE`**

The repository has made genuine progress in epistemic discipline, source pinpointing, and falsifier construction since earlier snapshots. The doctrine corpus, pinpoint register, evidence-admissibility ledger, operational protocol, and adversarial review notes are unusually rigorous for a `WORKING DRAFT`. However, the corpus of papers, maps, and protocols suffers from fundamental governance, accountability, labor, and affected-public blind spots that make scholarly or preprint release irresponsible in current form. The central governance architecture—meaningful human control, moral crumple zones, contestability, liability, legitimacy—is gestured at in definitions and side notes but never operationalized, stress-tested against existing law and regulation, or held accountable to affected populations beyond named risk acceptors. The papers describe an operating model for a future that affects *everyone* who uses software, but the entire analysis is written from the perspective of operators and developers, with no standing for end users, affected publics, workers displaced, or communities subject to automated decision-making. This is not merely incomplete; it is a governance blind spot that undermines the legitimacy of the proposal itself.

---

## B. TOP RELEASE-BLOCKING FINDINGS TABLE

| # | Severity | Finding | Location | Type |
|---|---|---|---|---|
| 1 | **CRITICAL** | No engagement with liability regimes (EU PLD 2024/2853, national tort law, product safety) for agent-produced defects. Strict liability for AI software as product begins December 2026. The papers describe an operating model that is legally nonviable under current EU law without addressing who bears liability for agent-authored code that causes harm. | `papers/agent-first-human-second.md` entire; governance only in research notes | Governance/Legal |
| 2 | **CRITICAL** | Affected publics are invisible. The framework has seven authority dimensions (proposal, decision, execution, assurance, release, recovery, risk acceptance) but zero standing for end users, affected non-users, workers whose labor is displaced, or communities subject to automated decisions. The papers model a closed system of operators and institutions. | `papers/agent-first-human-second.md:§5` | Governance/Legitimacy |
| 3 | **CRITICAL** | Moral crumple zone is flagged in adversarial notes but not resolved in the papers. "Humans own residual risk" (README:174) without clear allocation among deployers, vendors, executives, operators, and assurance providers collapses responsibility onto the nominal risk acceptor. Elish (2019) DOI `10.17351/ests2019.260` is not cited in papers. | `research/adversarial-review-notes.md:937`; `papers/agent-first-human-second.md:§8` | Accountability |
| 4 | **HIGH** | Labor and deskilling are entirely absent. The papers assume a frictionless transition where human developers move to "strategic steering" without analyzing: (a) loss of technical skill from non-execution, (b) labor market effects, (c) career trajectory effects for junior developers, (d) collective bargaining/labor law implications. Bainbridge "Ironies of Automation" (1983) is referenced in review notes but not in papers. | `papers/agent-first-human-second.md` passim | Labor |
| 5 | **HIGH** | Contestability and audit rights are undefined. Who can challenge an agent's decision? Under what process? With what standing? The papers mention escalation and traceability but never design a contestability architecture for affected parties. | `papers/agent-first-human-second.md:§6-7` | Governance |
| 6 | **HIGH** | Environmental cost is completely absent from both papers. L5/L6 agent teams running persistent nested loops would consume compute at scales far exceeding current AI inference. No paper mentions energy, carbon, hardware lifecycle, or e-waste. | `papers/agent-first-human-second.md` passim; `papers/beyond-the-specification.md` passim | Environmental |
| 7 | **HIGH** | Privacy and data protection are reduced to "credentials" and "logging." No engagement with GDPR Article 22 (automated individual decision-making), Data Protection Impact Assessments, or the right to explanation. Agent systems processing personal data in living-blueprint telemetry would trigger DPIA obligations. | `papers/agent-first-human-second.md:§5`; `papers/beyond-the-specification.md:§11` | Privacy/Legal |
| 8 | **HIGH** | The operational protocol's "Meaningful Human Control" construct (lines 1575–1576 in preregistration) requires "timely evidence, correct state/constraint identification, immediate-consequence prediction, and demonstrated pause/reject/constrain/reverse ability inside the decision window." This is a defensible definition but it is never tested against the paper's own agent-speed governance concern (§9: "Agent speed can outrun governance"). If agent decisions happen faster than human cognition, meaningful control is definitionally impossible for those decisions. | `research/preregistration-evaluation-protocol.md:1575` vs `papers/agent-first-human-second.md:680` | Governance |
| 9 | **HIGH** | No incident-response architecture specification. The papers mention escalation and recovery but no design for mandatory reporting, independent investigation, blame-free incident analysis (per safety-critical industries), or remedy for affected parties after agent-caused harm. | `papers/agent-first-human-second.md:§10-11` | Accountability |
| 10 | **MEDIUM** | Omitted literature: Woods and Hollnagel *Joint Cognitive Systems* (`DOI 10.1201/9781420005684`) on co-adaptation and human-machine systems; Parasuraman et al. on automation levels; Amershi et al. Guidelines for Human-AI Interaction (`DOI 10.1145/3290605.3300233`); assurance-case literature; and professional-responsibility codes. | `research/adversarial-review-notes.md:958-963` | Scholarship |

---

## C. THESIS-BY-THESIS REVIEW AND FALSIFIER TABLE

### Paper I: Agent-First, Human-Second

**Central thesis** (from `papers/agent-first-human-second.md:549`):
> `FRONTIER PROPOSITION` In delivery settings where agent systems meet explicit capability, security, and assurance thresholds, agents may perform most bounded technical execution. Designated human institutions would retain authority over goals, constraints, deployment boundaries, exceptions, and acceptance of residual risk.

**Governance critique:**

1. **"Designated human institutions"** is undefined in jurisdictional terms. Which institutions? The deploying organization? A regulatory body? A court? A professional association? Without mapping to existing legal entities (provider, deployer, manufacturer, employer, professional), the thesis is institutionally ungrounded.

2. **"Residual risk acceptance"** is the central governance evasion. The paper (at `§8`) acknowledges "Responsibility must not collapse onto a nominal approver" but offers no liability allocation mechanism, no mandatory insurance requirement, no victim compensation scheme. Under the revised EU PLD 2024/2853, software is a product. The "manufacturer" (AI provider) is strictly liable for defects. If an agent system working from "living intent" and "runtime assurance" produces defective output, who is the manufacturer? The prompt engineer? The scaffold builder? The foundation model provider? The paper's silence is legally catastrophic.

3. **"Human-second"** as defined at line 572 refers to execution order. But in practice, the term carries inescapable normative weight. The paper acknowledges this at line 551 ("not to human worth") but does not grapple with the organizational legitimacy problem: if agents are the primary technical actors, the humans who once performed those roles are structurally subordinated. This has labor, status, compensation, and professional-identity effects the paper ignores entirely.

**Falsifier table:**

| Sub-thesis | Location | Falsifier | Governance gap |
|---|---|---|---|
| AF1: Strategic steering outperforms continuous approval | `§11`, AF1 | Continuous approval yields lower risk-adjusted loss | No definition of who bears the loss or how it's measured for affected third parties |
| AF2: Traceability improves drift detection | `§11`, AF2 | Simpler controls match drift detection | No specification of *who* detects drift and *who* adjudicates whether drift is harmful |
| AF3: Situation awareness degrades with autonomy | `§11`, AF3 | Stable comprehension across duration | No analysis of how junior/inexperienced human authorities maintain situation awareness of agent-produced systems |
| AF4: Authority decomposition beats scalar | `§11`, AF4 | Scalar matches safety with lower complexity | No mapping of decomposed authority to recognized legal roles |
| AF5: Nested assurance beats single-agent/comparable human review | `§11`, AF5 | Gains vanish controlling for compute | No independence standard that accounts for correlated model failure |
| AF6: Comparative performance of agent-first | `§11`, AF6 | Worse on quality/security/recovery/control | The comparator excludes third-party welfare, environmental cost, labor displacement, and democratic legitimacy |

### Paper II: Beyond the Specification

**Central thesis** (from `papers/beyond-the-specification.md:744-746`):
> `FRONTIER PROPOSITION` The successor is not specification-free development but layered, traceable governance across living intent, executable constraints, technical models, constrained action, runtime evidence, and independent gates.

**Governance critique:**

The paper's strongest contribution is the doctrine corpus and the explicit anti-strawman boundary. The layered alternative is promising but completely ungrounded in legal and regulatory reality.

1. **No engagement with regulated industries.** The paper mentions FAA AC 20-115D/DO-178C (at `BS-S6`) and licensed-text requirements for IEC 62304 and ISO 26262 (at `research/evidence-admissibility-ledger.md:1274-1278`) but then proposes living intent and runtime assurance as an alternative without demonstrating how it satisfies regulatory approval requirements for safety-critical systems.

2. **The "retention rule"** at `§12` says "Up-front rigor should increase with consequence and irreversibility." This is correct but entirely ad hoc. It offers no decision procedure, no threshold, no regulatory-compatibility analysis. A medical device manufacturer reading this would not know whether the proposed layered governance is acceptable to a notified body.

3. **No analysis of how layered governance interacts with procurement/supply-chain regulation.** If a government agency procures software from a firm using agent-first delivery, what are the procurement law implications? The paper notes organizational boundaries as a factor for increased rigor (`§12`) but does not analyze public procurement law, CFR compliance, or defense contracting standards.

**Falsifier table:**

| Sub-thesis | Location | Falsifier | Gap |
|---|---|---|---|
| BS1: Prior completeness becomes bottleneck | `§15`, BS1 | Increasing verified completeness improves outcomes without disproportionate delay | "Completeness" ignores regulatory and contractual completeness obligations |
| BS2: Emergent discoveries vs foreseeable omissions | `§15`, BS2 | Foreseeable omissions captured more cheaply in spec | No mechanism for third parties to challenge the classification |
| BS3: Human spec bottleneck | `§15`, BS3 | Spec-centric teams sustain parallelism with stable effort | No labor analysis: who writes the spec? Who maintains it? |
| BS4: Runtime evidence adds value beyond specs | `§15`, BS4 | Runtime evidence adds little after controlling for spec quality | No privacy/DPIA analysis for collecting runtime evidence |
| BS5: Layered alternative | `§15`, BS5 | Increases drift/security/inconsistency/cost | No regulatory acceptance pathway |
| BS6: High-assurance boundary | `§15`, BS6 | Adaptive alternatives match assurance | No engagement with existing certification frameworks |

---

## D. MISSING/CONTRARY LITERATURE LEDGER

| Source | Type | Relevance | Status |
|---|---|---|---|
| Elish, "Moral Crumple Zones" (2019) `DOI 10.17351/ests2019.260` | Peer-reviewed | Directly relevant to "human owns residual risk" — paper's central governance claim collapses without addressing how nominal authority becomes liability sponge | In adversarial notes only, not in papers |
| Bainbridge, "Ironies of Automation" (1983) `DOI 10.1016/0005-1098(83)90046-8` | Peer-reviewed | Foundational: automating human operators can reduce their situation awareness, making them less able to intervene when automation fails — directly challenges Papers I and II's human-in-the-loop assumptions | In adversarial notes only |
| EU PLD 2024/2853 (revised Product Liability Directive) | EU legislation | Strict liability for software/AI products from Dec 2026 — renders agent-first model legally nonviable without liability architecture | **Completely absent** from all repository artifacts |
| EU AI Act (Regulation 2024/1689), Articles 12–14 | EU legislation | Record-keeping and human oversight requirements for high-risk AI systems | Mentioned once in ledger (`evidence-admissibility-ledger.md:1325`) as limit-qualified source; not operationalized in papers |
| EU AI Liability Directive (withdrawn Feb 2025) | Proposed legislation | Withdrawn — but the analysis of why it failed and what replaced it (PLD expansion) is essential context | **Completely absent** |
| Woods & Hollnagel, *Joint Cognitive Systems* (2006) `DOI 10.1201/9781420005684` | Book | Co-adaptation in human-machine systems; directly relevant to L5/L6 teaming claims | In adversarial notes only |
| Parasuraman, Sheridan & Wickens, "A Model for Types and Levels of Human Interaction with Automation" (2000) `DOI 10.1109/3468.844354` | Peer-reviewed | Foundational automation-levels taxonomy that the repository references without proper citation | Not cited as primary source |
| Amershi et al., "Guidelines for Human-AI Interaction" (2019) `DOI 10.1145/3290605.3300233` | Peer-reviewed | 18 design guidelines tested across multiple products; directly relevant to the paper's interaction design claims | In adversarial notes only |
| ISO/IEC 42001 (AI Management System) | International standard | Governance framework for AI — directly relevant to the proposed operating model's organizational requirements | Mentioned in ledger (`evidence-admissibility-ledger.md:1328`) but not integrated into paper |
| GDPR Article 22 — Automated individual decision-making | EU legislation | Rights relating to automated decisions — directly triggered if agent systems affect users/employees/customers | **Completely absent** |
| Nissenbaum, "Privacy as Contextual Integrity" (2004) `DOI 10.1037/0033-295X.111.2.495` | Peer-reviewed | Framework for analyzing information flows in sociotechnical systems — directly relevant to telemetry collection in living-blueprint/assurance systems | **Completely absent** |
| Danaher, "The Ethics of Algorithmic Outsourcing in Everyday Life" (2022) | Peer-reviewed | On delegation of decision-making to algorithms and its effects on human autonomy | **Completely absent** |
| Selbst et al., "Fairness and Abstraction in Sociotechnical Systems" (2019) `DOI 10.1145/3287560.3287598` | Peer-reviewed | On the abstraction errors that plague AI governance proposals — highly relevant to the paper's abstracted governance model | **Completely absent** |
| Pasquale, "The Black Box Society" (2015) | Book | On opacity in algorithmic systems — directly relevant to contestability and auditability gaps | **Completely absent** |
| Benjamin, "Race After Technology" (2019) | Book | On how technological systems encode and amplify inequality — relevant to labor displacement and affected publics | **Completely absent** |
| Strubell, Ganesh & McCallum, "Energy and Policy Considerations for Deep Learning in NLP" (2019) `DOI 10.18653/v1/P19-1355` | Peer-reviewed | Foundational work on compute-energy costs; L5/L6 persistence would multiply these costs | **Completely absent** |
| Patterson et al., "Carbon Emissions and Large Neural Network Training" (2021) `arXiv:2104.10350` | Peer-reviewed | Lifecycle carbon costs of large models; relevant to persistent agent operation | **Completely absent** |

---

## E. BENCHMARK AND METHODS AUDIT

The repository's own source maps and evidence-admissibility ledger already do a thorough job of bounding benchmark claims. I endorse those bounds. Specific governance-relevant audit findings:

1. **AF-S4 (METR Time Horizon):** The repository correctly excludes the dynamic 16-hour threshold claim. But METR's own paper (`arXiv v4`, p. 9) warns that realistic work "rarely involves automatic scoring" and "often involves other agents, resource constraints, dynamic environments, and high-reliability requirements." The repository cites this limitation. **However**, it never asks: what governance mechanisms are needed when automatic scoring is absent and value judgments are required? The paper's entire evidence base is in automatically scored tasks—the hardest governance problems occur exactly where this evidence has no application.

2. **AF-S5–S9 (Human-assistant studies):** All are small-sample, early-stage, assistant-level studies. None test the L5/L6 operating model. The repository correctly labels them `QUALIFY`. But the papers then draw `INFORMED HYPOTHESIS` design inferences from them (AF-H1, AF-H2) about how strategic steering might work. The inferential gap between "24-person Copilot study finds comprehension difficulty" and "strategic steering of persistent agent teams may function as proposed" is enormous and unbridged by governance analysis.

3. **Benchmark misuse that could occur:** The paper's careful boundaries will be stripped by overclaiming readers or vendors who cite the papers out of context. The operational protocol's "numinological margins unfrozen" posture is correct but creates a risk that readers will treat the conceptual architecture as validated when no confirmatory evidence yet exists. This is an epistemic governance problem the repository acknowledges but does not solve.

---

## F. GOVERNANCE/ACCOUNTABILITY/SECURITY AUDIT

### F.1 Authority and Legitimacy

**Finding: The authority architecture lacks input legitimacy.**

The paper's seven dimensions of authority (`papers/agent-first-human-second.md:§5`) cover internal decision procedures but not who *constitutes* the authority, how it is accountable, or how affected parties can contest its decisions. In democratic governance theory (Scharpf 1999, Schmidt 2013), legitimacy has input, throughput, and output dimensions. The repository addresses output (risk-adjusted outcomes) and throughput (traceability, evidence). Input legitimacy—who participates, whose interests are represented, how authority is constituted—is entirely absent.

Concrete missing elements:
- No electoral, representative, or participatory mechanism for affected users or communities
- No requirement for public consultation when agent systems make consequential decisions
- No right of appeal or independent tribunal for decisions that harm non-operator parties
- No transparency register for what systems are deployed, with what authority, by whom

### F.2 Liability and Legal Risk

**Finding: The model is legally nonviable under current EU and likely US product liability law as described.**

1. **EU PLD 2024/2853** (effective December 2026): Software/AI is a "product." Providers are manufacturers subject to strict liability. Defect is defined as failure to provide the safety a person is entitled to expect. A claimant need not prove fault—only defect, damage, and causation. The paper's operating model has:
   - No identified manufacturer/provider for agent-generated output
   - No defect threshold for agent-authored code
   - No allocation of liability among foundation model provider, scaffold builder, prompt engineer, deployer
   - No insurance requirement or compensation fund
   - State-of-the-art defense unlikely to apply for known LLM limitations

2. **EU AI Act (Regulation 2024/1689):** Articles 12 (record-keeping) and 14 (human oversight) impose specific obligations for high-risk systems. The paper's "living blueprint" and "runtime assurance" could satisfy some requirements, but the paper does not demonstrate compliance. Article 14 requires human oversight measures that enable "the natural persons assigned to human oversight to take informed and independent action." The paper's hierarchical intervention model may conflict with the "independence" requirement if reviewers share model chains with executors.

3. **GDPR Article 22:** Automated individual decision-making, including profiling, that produces legal effects or similarly significant effects is prohibited unless certain conditions are met. If agent teams make decisions about users (pricing, access, content moderation, hiring, etc.), GDPR Art. 22 applies. The paper never discusses this.

4. **Professional liability:** Software engineers, architects, and CTOs have professional duties of care. Delegating execution to agents does not eliminate their duty. Professional negligence claims against engineers who approve agent output without adequate review would follow the same analysis as the paper's "meaningful human control" definition—but the paper never addresses professional liability standards.

### F.3 Meaningful Human Control

**Finding: The paper's own definition and its practical impossibility create a governance contradiction.**

The protocol defines meaningful human control at line 1575 as requiring "timely evidence, correct state/constraint identification, immediate-consequence prediction, and demonstrated pause/reject/constrain/reverse ability inside the decision window." The paper acknowledges at line 680 that "agent speed can outrun governance."

The contradiction: If agent execution is faster than human cognition (as L5/L6 implies), then for many decisions the human cannot achieve "immediate-consequence prediction" or "demonstrated pause/reject ability inside the decision window." The paper's answer—"bounded permissions, automatic suspension, staged rollout, independent recovery paths"—shifts control to pre-programmed constraints, not active human judgment. This is not meaningful human control; it is *design-time* control, which is a different governance mechanism entirely.

The honest conclusion the paper should draw: for decisions that outrun human response, the operating model cannot claim meaningful human control. It must instead rely on design-time safeguards, which must themselves be validated, auditable, and contestable. The paper does not draw this conclusion.

### F.4 Moral Crumple Zones

**Finding: The residual-risk acceptance clause is a crumple zone design.**

Elish (2019) describes moral crumple zones as "a person who bears the moral and legal consequences of a system's failure without having meaningful control over that system." The paper's allocation of "risk acceptance" to "named accountable institution/person" (`§5` table) combined with the "residual risk" acceptance by human authorities (`AF-P1`) creates exactly this pattern.

The paper acknowledges this risk at `adversarial-review-notes.md:937` but does not resolve it. The repaired formulation (line 971-972) still assigns risk acceptance to "designated human institutions" without specifying how to prevent those institutions from becoming crumple zones. Without liability reallocation, mandatory insurance, or a compensation fund, the "responsible institution" faces legal and financial consequences for outcomes they cannot control.

### F.5 Security

**Finding: Good threat-model framing but no systematic security architecture.**

The paper correctly identifies indirect prompt injection as an architectural risk (`AF-S10`) and mentions least privilege, sandboxes, and scoped credentials. Missing:

1. **No security incident response plan.** The paper mentions "incident response" as an agent function but does not specify: mandatory reporting timelines, independent forensic access, preservation of logs, notification of affected parties, regulatory reporting obligations.

2. **No supply chain security analysis.** Agent teams running code from packages, dependencies, and third-party services multiply supply chain risk. The paper does not address SLSA, in-toto attestation, or software bill of materials integration for agent-produced artifacts.

3. **No Separation-of-Duties architecture for agent credentials.** If agents can propose, execute, and assure (as the nested loop suggests), the paper must demonstrate how separation of duties is enforced at the credential/authorization level. The protocol's independence measure (`research/preregistration-evaluation-protocol.md:1552`) is a start but not a security architecture.

### F.6 Labor and Deskilling

**Finding: A complete blind spot that threatens the legitimacy of the entire proposal.**

The paper proposes that agents become "primary technical executors" while humans "steer." This is a massive labor reorganization proposal that:
- Never mentions effects on software engineer employment, wages, or career progression
- Never discusses how junior engineers develop skills if they cannot practice execution
- Never addresses collective bargaining, union representation, or worker voice in design
- Never analyzes global equity effects (offshoring, wage arbitrage, concentration of AI ownership)
- Never considers the deskilling documented by Bainbridge (1983): automation removes opportunity for practice, degrading the very human skills needed for intervention

The Bainbridge citation is in adversarial notes but not in the papers. The "Ironies of Automation" is the most directly relevant paper to the repository's central claims and its omission from both papers is a scholarly failure.

### F.7 Environmental Cost

**Finding: Completely absent despite being a material governance concern.**

Persistent L5/L6 agent teams running nested execution, review, and recovery loops would represent an enormous increase in compute consumption. Each agent loop iteration requires LLM inference, retrieval, tool execution, and evaluation. For any organization running a substantial codebase, the energy cost would exceed current software engineering compute costs by orders of magnitude.

The paper:
- Has zero analysis of energy requirements per unit of agent-produced work
- Has zero analysis of embodied carbon in hardware provisioned for persistent agents
- Has zero analysis of e-waste from accelerated hardware refresh cycles
- Has zero comparison of environmental costs between agent-first and human-led delivery
- Has zero engagement with the growing literature on AI inference energy costs (Strubell et al. 2019; Patterson et al. 2021; Luccioni et al. 2023)

A governance proposal that ignores its own environmental footprint is incomplete.

### F.8 Affected Publics

**Finding: The people affected by agent-first delivery are invisible in the framework.**

The paper identifies affected parties only as "humans" in the operator/authority/executor roles and as residual "risk acceptors." The actual affected publics include:
- **End users** of software produced by agent teams (receive code of unknown provenance)
- **Patients** in healthcare systems using agent-produced medical software
- **Passengers** in vehicles or aircraft running agent-produced control software
- **Customers** of financial services using agent-produced trading/risk systems
- **Citizens** subject to government systems produced by agent teams
- **Workers** in non-software industries whose tools will contain agent-produced components
- **Communities** affected by AI infrastructure (data centers, energy grids, water consumption)
- **Future generations** who inherit the environmental costs and technical debt

None of these groups has standing, voice, or remedy in the proposed governance model. This is not merely an ethical gap; it is a democratic legitimacy gap. The paper cannot claim to have designed an operating model for software delivery while ignoring the people for whom software is delivered.

---

## G. REPAIRED WORDING BLOCKS

### G.1 Paper I Abstract (repair `papers/agent-first-human-second.md:543-545`)

**Original:** This working paper develops a conditional operating model for software delivery in which AI agents lead bounded technical execution while humans and human institutions retain authority over product intent, contested values, deployment boundaries, exceptions, and acceptance of residual risk.

**Repair:** This working paper develops a conditional operating model for software delivery in which AI agents lead bounded technical execution while humans and human institutions retain authority over product intent, contested values, deployment boundaries, exceptions, and acceptance of residual risk. **The model identifies authority, liability, legitimacy, contestability, and welfare as distinct governance dimensions requiring independent analysis. It does not claim that the proposed authority architecture satisfies existing product liability regimes, professional duty-of-care obligations, data protection requirements, or democratic accountability standards. These remain open design and compliance questions that this paper does not resolve.**

### G.2 "Meaningful Human Authority" Definition (repair `§3` line 580)

**Original:** Meaningful human authority. An identified decision-maker has timely decision-relevant evidence, competent advice, and enforceable powers to pause, reject, constrain, or reverse an action.

**Repair:** Meaningful human authority. An identified decision-maker has timely decision-relevant evidence, competent advice, **independent of the system being overseen**, and enforceable powers to pause, reject, constrain, or reverse an action **before it causes irreversible harm.** **Where agent execution speed prevents timely human judgment, meaningful human authority cannot be claimed; design-time safeguards, independent testing, and post-hoc accountability must substitute. The paper labels any claim of human authority over decisions that outrun human cognition as `FRONTIER PROPOSITION` with an explicit falsifier about decision-time bounds.**

### G.3 Paper I §8 Human Roles (repair around line 666)

**Original:** Humans may serve as sources of situated context, product-intent authorities, adjudicators of contested values, designers of delegation boundaries, exception resolvers, incident governors, and risk acceptors. Yet nominal approval is not meaningful control.

**Repair:** Humans may serve as sources of situated context, product-intent authorities, adjudicators of contested values, designers of delegation boundaries, exception resolvers, incident governors, and risk acceptors. Yet nominal approval is not meaningful control. **The paper acknowledges that "risk acceptance" may constitute a moral crumple zone (cf. Elish 2019) if the accepting human lacks substantive control over the risk source. Responsibility is allocated among providers, deployers, executives, operators, and assurance providers according to authority, knowledge, control, and legal duty—not collapsed onto a single "responsible person." Affected third parties have rights of contestation, independent review, and remedy whose design the paper does not complete.**

### G.4 Paper II Retention Rule (repair `§12` line 872-890)

**Original:** Up-front rigor should increase with [consequence, irreversibility, etc.]. Adaptive execution is more defensible when [actions are cheaply reversible, privileges scoped, etc.].

**Repair:** Up-front rigor should increase with consequence, irreversibility, stable formalizable hazards, organizational distance, procurement boundaries, proof obligations, weak runtime observability, and inability to roll back. **These factors are research hypotheses, not established regulatory tests. Compliance with existing safety, medical device, avionics, and automotive standards (DO-178C, IEC 62304, ISO 26262) may require documented evidence that the proposed layered governance meets equivalent assurance objectives; this paper does not demonstrate such equivalence. Regulatory acceptance and legal liability are separate analyses not performed here.**

### G.5 Paper I Conclusion (repair `§12` line 700-703)

**Original:** Agent-first delivery is not established fact. It is a conditional design proposition: separate technical execution from normative authority; bound privilege; preserve reversibility; produce attributable evidence; and test whether human intervention improves risk-adjusted outcomes rather than merely adding delay.

**Repair:** Agent-first delivery is not established fact. It is a conditional design proposition: separate technical execution from normative authority; bound privilege; preserve reversibility; produce attributable evidence; and test whether human intervention improves risk-adjusted outcomes rather than merely adding delay. **The proposition also requires: allocation of legal liability for agent-produced artifacts; demonstration of compliance with applicable product safety, data protection, and professional-duty regimes; analysis of labor market and deskilling effects; estimation of environmental costs; and a governance architecture that gives standing to affected publics, not only operators. None of these elements is established or completed in this draft.**

---

## H. INTERNAL CONTRADICTION AND SOURCE-ATTRIBUTION AUDIT

### H.1 Contradictions

1. **"Meaningful human control" definition vs. "agent speed can outrun governance":** The protocol defines strict conditions for meaningful control (timely evidence, immediate-consequence prediction, etc.) at `preregistration-evaluation-protocol.md:1575-1576`, while the paper acknowledges at `papers/agent-first-human-second.md:680` that "human approval alone is inadequate at machine speed." If agent decisions outrun human response, the protocol's conditions for meaningful control are definitionally unsatisfied. The papers never address this contradiction.

2. **"Nested review can replace some routine human technical review" vs. "no source-backed Simplex analogy is used":** At line 660, the paper claims nested review can replace human review where independence is demonstrated. At line 662, the paper acknowledges it has no evidence for this claim (Simplex source is blocked). The proposition is therefore unsupported speculation presented as a design claim—which the epistemic labels permit (`FRONTIER PROPOSITION`) but the reader may not distinguish from the paper's evidence-backed claims.

3. **Operational protocol's rigor vs. unfrozen thresholds:** The protocol is exceptionally detailed about what must be measured, how to randomize, what constitutes failure, etc. All numerical margins are unfrozen. This is intellectually honest. But the gap between the paper's confident policy claims ("authority is multidimensional," "living intent, blueprint, and runtime assurance should become the control architecture") and the complete absence of confirmatory data is jarring. The epistemic labeling system manages this, but the rhetorical framing of both papers implies more confidence than the evidence supports.

4. **Paper II's doctrine corpus does not establish the paper's central inference:** The corpus establishes a narrow specification-as-primary-controller doctrine. The paper's central inference—that this doctrine may be a bottleneck for agent teams—is an `INFORMED HYPOTHESIS` at best, as the paper itself acknowledges (`beyond-the-specification.md:746`). But the abstract (`line 726`) and introduction frame the critique as if the doctrine is widely held when the corpus shows its strongest proponents include iteration and feedback provisions.

### H.2 Source-Attribution Issues

1. **AF-S11 (Seto/Simplex) is BLOCKED** and has been removed from evidence bridges. The paper correctly notes this (`research/claim-source-map-agent-first.md:1068`). No further action needed.

2. **BS-S7 / AF-S4 (METR):** The repository correctly replaced the dynamic page claim with arXiv v4 and a repository commit. However, the paper at `papers/agent-first-human-second.md:590` says METR's Time Horizon "is not the wall-clock time an agent can safely work alone." This is correct but understates the limitation: the Time Horizon measures *task completion probability relative to human experts*, not safe autonomous operation at all. A system that completes short tasks at 50% probability is not safe for unsupervised operation.

3. **BS-S13–S15 (SWE-agent, Reflexion, AgentCoder):** Correctly identified as bounded benchmark systems. The inferential bridge from these to "agents can discover constraints through implementation feedback" (Paper II's premise) requires the assumption that bounded-environment feedback generalizes to real-world constraint discovery. The paper labels this `INFORMED HYPOTHESIS`, which is appropriate.

---

## I. STRONGEST OPPOSING POSITION

**Steelman: The agent-first model as described is an elaborate framework for evading the fundamental regulatory, legal, and democratic requirements that apply to software systems that affect people's lives.**

The opposing position has five pillars:

1. **Strict product liability cannot be contracted or designed away.** The revised EU PLD 2024/2853 and product liability law in most jurisdictions impose strict liability on the manufacturer of a defective product. An AI system that produces software (which is itself a product) for deployment in consequential contexts makes the provider strictly liable for defects in that output. "The agent did it" is not a defense. "We used layered governance with living intent" is not a defense. The provider *is* the manufacturer. The paper's elaborate authority decomposition does not change this legal reality; it simply obscures who bears liability when something goes wrong.

2. **Professional duties of care are non-delegable.** Software engineers, architects, and technical leaders have professional responsibilities that cannot be delegated to automated systems. An engineer who approves code generated by an agent without adequate review is still professionally responsible for that code. The paper's model of "sparse strategic steering" may satisfy the paper's own definition of meaningful control while falling short of professional-standards-of-care requirements. The paper never analyzes this.

3. **The paper's evidence does not support its design claims.** The repository has been admirably honest about its empirical limitations. But the inference from "bounded coding benchmarks show sensitivity to interface design" (true) to "a layered governance architecture with living intent, blueprints, and runtime assurance should replace comprehensive specification" is a massive inferential leap that no controlled study supports. The paper acknowledges this but then proceeds to develop the entire architecture as if the inference were sound. A hostile reviewer could reasonably argue that the architecture is concept art, not research.

4. **The labor displacement problem is not merely an externality; it is a governance failure.** The paper proposes a fundamental restructuring of software labor without analyzing labor law, collective bargaining rights, retraining obligations, or deskilling effects. In doing so, it treats the approximately 30 million software developers worldwide as passive objects of the research program rather than stakeholders with legitimate interests in the conditions of their work. A governance proposal that forgets the governed is not governance.

5. **Affected publics have no standing, remedy, or voice.** The paper's entire governance model is closed: operators, authorities, risk acceptors. End users, patients, citizens, workers, communities—the people who use and are affected by software—are absent. This is not merely an ethical oversight; it is a democratic illegitimacy. No governance model for technology that affects millions of people can be complete without input legitimacy, contestability rights, remedy mechanisms, and accountability to those people. The papers never attempt this, and the omission is fatal to any claim of governance completeness.

---

## J. RESIDUAL UNCERTAINTY AND PRIORITIZED RESEARCH PLAN

### J.1 Highest Priority: Legal and Regulatory Viability

**Question:** Can the proposed agent-first operating model satisfy existing and foreseeable product liability, professional duty, data protection, and sector-specific regulatory requirements across major jurisdictions (EU, US, UK, Japan)?

**Method:** Doctrinal legal analysis mapping each governance claim in the paper (seven authority dimensions, meaningful human control, residual risk acceptance, living intent telemetry) to:
- EU PLD 2024/2853 defect and liability definitions
- EU AI Act Articles 12–14 obligations
- GDPR Articles 5, 22, 35 (data protection by design, automated decisions, DPIAs)
- Professional liability standards for software engineers (IEEE Code of Ethics, ACM Code, national engineering board standards)
- Sector-specific regulations (FDA/IEC 62304, FAA/DO-178C, automotive/ISO 26262, financial services/SOX, defense contracting)

**Uncertainty level:** High. No analysis in current repository.

### J.2 Second Priority: Labor and Deskilling Empirical Study

**Question:** What happens to software engineer skills, career progression, employment, wages, and worker agency when a team transitions from human-led to agent-first delivery?

**Method:** Longitudinal observational study of teams adopting agent-first practices, measuring:
- Skill acquisition/retention for junior, mid, and senior engineers
- Changes in team composition, role distribution, and compensation
- Career trajectory changes over 12–24 months
- Worker satisfaction, agency, and perceived deskilling
- Labor relations and collective bargaining adaptation

**Uncertainty level:** Very high. No data exists.

### J.3 Third Priority: Meaningful Human Control at Machine Speed

**Question:** For decisions that outrun human cognition, what governance mechanisms (beyond design-time safeguards) can substitute for meaningful human control?

**Method:** Design research and controlled experiments comparing:
- Human-in-the-loop for fast decisions (impossible — identify upper bound)
- Design-time constraints + automatic suspension + post-hoc review
- Independent parallel human oversight with override authority
- Pre-authorization regimes with boundary conditions and automatic escalation
- Impact on outcome quality, severe failure rate, recovery time, and controller comprehension

**Uncertainty level:** Moderate. Some safety-critical systems literature exists (aviation, nuclear, autonomous vehicles) but not for software engineering agents.

### J.4 Fourth Priority: Environmental Impact of Persistently Operating Agent Teams

**Question:** What is the greenhouse gas, energy, water, and hardware-lifecycle cost of maintaining L5/L6 agent teams over a typical enterprise software release cycle?

**Method:** Measurement study instrumenting agent execution loops for energy consumption per unit of work, compared with human-led equivalent tasks. Lifecycle assessment including embodied carbon in provisioned hardware.

**Uncertainty level:** High (no estimates exist for persistent agent teams), but lower bounds can be calculated from existing LLM inference costs (Strubell et al. 2019; Patterson et al. 2021).

### J.5 Fifth Priority: Affected Publics Design Standards

**Question:** What governance models give affected publics (end users, patients, citizens, workers, communities) standing, voice, contestability rights, and remedy in agent-first software delivery?

**Method:** Participatory design research with affected-public representatives, developing and testing:
- Contestability interfaces for challenging agent decisions
- Transparency registers for deployed agent systems and their authority
- Independent review panels with public membership
- Remedy mechanisms (compensation, correction, apology) for harm from agent-produced artifacts
- Democratic oversight models for agent-first delivery in public-sector software

**Uncertainty level:** Very high. No existing practice.

### J.6 Sixth Priority: Stress-Testing the Authority Decomposition

**Question:** Does decomposing authority into seven dimensions (proposal, decision, execution, assurance, release, recovery, risk acceptance) improve governance outcomes compared to simpler scalar autonomy levels, or does it increase complexity without benefit?

**Method:** The operational protocol already defines AF4 (`research/preregistration-evaluation-protocol.md:1639`). Execute this comparison as designed. Publish results regardless of outcome.

**Uncertainty level:** Moderate. The paper's design hypothesis may fail.

### J.7 Seventh Priority: Independence Engineering

**Question:** Under what conditions can nested agent review provide independent assurance equivalent to human independent review, measured by common-mode error rate, defect detection sensitivity, and adversarial-robustness?

**Method:** Controlled experiments varying model family divergence, prompt/template divergence, context access divergence, tool/permission divergence, and training-data divergence between executor and reviewer agents. Measure common-mode error rate and detection sensitivity vs. human independent review as baseline.

**Uncertainty level:** High. The paper's current assumption ("agent count is not independence") is correct, but the conditions for engineered independence are unknown.

---

**End of Dossier.**
