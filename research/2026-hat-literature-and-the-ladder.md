# The Human-AI Teaming literature and the sophistication ladder

**Date:** 2026-07-30
**Scope:** provenance audit of the HAT/HAIT frameworks the ladder leans on; the 2026 literature that
should carry the ladder paper; verification of the three-durable-reasons argument; prior art on
sophistication ladders; and the strongest published counter-argument to sparse-human autonomy.
**Status:** research record. Not a paper. Written to be cited by `papers/sophistication-ladder.md`.

---

## 0. Method, and what this search could and could not see

General web search was unavailable for this session (search budget exhausted before the first query).
All retrieval was done through the arXiv API, the Crossref API, the Semantic Scholar single-record
API, and direct fetches of arXiv abstract and PDF endpoints. Full texts were pulled and read locally
for the four sources that carry the most weight (Fourati et al. 2026, Cukurova 2026, Crowley et al.
2023, Hu et al. 2026).

**What that means for coverage, stated so the gap is not silently inherited:**

- Peer-reviewed and preprint literature: well covered. arXiv abstract search and Crossref
  bibliographic search both worked and were used exhaustively on the relevant phrases.
- Grey literature, vendor documentation, standards bodies, and industry autonomy ladders (SAE-style
  L0–L5 marketing frameworks, cloud-vendor "agent maturity" models, EU AI Act guidance documents):
  **not covered.** If the ladder paper wants to claim novelty against industry frameworks rather
  than against the literature, that scan has not been done here.
- Two items the brief assumes exist could not be found at all. They are reported in §1.9 as
  not-found rather than reconstructed.

Every citation below was retrieved, not recalled. Where a claim is my inference rather than the
source's, it is marked `INFERENCE`.

---

## 1. Provenance audit — what each framework actually claims, and when

The brief's synthesis borrows seven framework families. Six exist and are correctly named. Two are
described in ways the sources do not support. Two more are being carried from domains that make the
analogy load-bearing in a way the project explicitly exists to reject.

### 1.1 Levels of automation — Sheridan & Verplank (1978); Parasuraman, Sheridan & Wickens (2000)

**Sheridan, T. B. & Verplank, W. L. (1978). *Human and Computer Control of Undersea Teleoperators*.**
MIT Man-Machine Systems Laboratory technical report, Office of Naval Research. DTIC ADA057655,
doi:10.21236/ada057655.

This is the origin of the ten-level automation scale. Three facts about it matter and are usually
dropped:

1. It is **a technical report to a naval funder, not a peer-reviewed framework.** It was never
   validated as a measurement instrument.
2. Its subject is **teleoperation of undersea manipulators** — a human moving a robot arm through
   a communication delay. The "levels" describe how much of a *motor command* the computer fills in.
3. Sheridan himself later argued the framework is routinely over-read. See Sheridan (2017),
   "Comments on 'Issues in Human–Automation Interaction Modeling'", *Journal of Cognitive
   Engineering and Decision Making*, doi:10.1177/1555343417724964.

**Parasuraman, R., Sheridan, T. B. & Wickens, C. D. (2000). "A model for types and levels of human
interaction with automation." *IEEE Transactions on Systems, Man, and Cybernetics – Part A* 30(3):
286–297.** doi:10.1109/3468.844354.

The actual claim of this paper is **the opposite of a one-dimensional ladder.** Its contribution is
that a single "level of automation" is an inadequate descriptor, and that automation must be
described as a **stage × level** matrix: four information-processing stages (information acquisition,
information analysis, decision and action selection, action implementation), each independently
automatable to a different degree.

> `CORRECTION` **A one-dimensional L1–L6 ladder reproduces exactly the simplification that
> Parasuraman, Sheridan & Wickens (2000) was written to correct.** A system can be fully automated
> at implementation and barely automated at decision selection. The owner's own architecture has
> this shape: research and implementation are at one level, option selection at another, final
> check at a third. Citing PSW 2000 as support for a single ladder position misstates it. Either
> the ladder scores *per stage* — which is a real improvement and is well-founded — or it should
> stop citing PSW 2000 as its ancestor.

> `BORROWED CEILING` Both sources are **pre-LLM by 26 and 48 years**, and both come from
> supervisory control of physical machinery. Their unit of analysis is a control loop with a
> human in it in real time. Nothing in either measures, or could measure, an agent that reads a
> repository, forms a plan, and writes code overnight. Use them as the historical origin of the
> vocabulary, and say so. Do not use them as evidence about anything.

### 1.2 Joint Cognitive Systems — Hollnagel & Woods (1983, 2005)

**Hollnagel, E. & Woods, D. D. (1983). "Cognitive Systems Engineering: New wine in new bottles."
*International Journal of Man-Machine Studies* 18(6): 583–600.** doi:10.1016/S0020-7373(83)80034-0.
**Hollnagel, E. & Woods, D. D. (2005). *Joint Cognitive Systems: Foundations of Cognitive Systems
Engineering*. CRC Press.** doi:10.1201/9781420038194. Companion volume: **Woods & Hollnagel (2006),
*Joint Cognitive Systems: Patterns in Cognitive Systems Engineering*,** doi:10.1201/9781420005684.

The central claim of Cognitive Systems Engineering is that **the unit of analysis is the joint
system**, and that the whole practice of decomposing a system into "what the human does" and "what
the machine does" — function allocation, MABA-MABA lists, and by extension levels of automation —
is the error being diagnosed. Hollnagel and Woods are not proposing a more advanced form of
human-machine coupling. They are proposing a different object of study.

> `CORRECTION` **"Joint Cognitive System" is not a rung.** Placing it at L5, above "adaptive
> teammate", inverts the source: JCS is the frame within which any of L1–L6 would be described, not
> a state a system arrives at when coupling gets tight enough. The brief's L5 gloss — "tight
> coupling, continuous co-adaptation" — is a reasonable description of a *sophisticated* joint
> cognitive system, but every L1 tool is also a joint cognitive system in Hollnagel and Woods'
> sense, badly designed. If the ladder keeps the name at L5 it should say explicitly that it is
> using the term for a degree of coupling and that this is a departure from the source.

The Woods lineage does contain a genuinely usable rung criterion, but it is in a different paper:
**Klein, G., Woods, D. D., Bradshaw, J. M., Hoffman, R. R. & Feltovich, P. J. (2004). "Ten
Challenges for Making Automation a 'Team Player' in Joint Human-Agent Activity." *IEEE Intelligent
Systems* 19(6): 91–95.** doi:10.1109/MIS.2004.74. The ten challenges (basic compact, predictability,
directability, status signalling, observability, goal negotiation, attention management, cost
control, etc.) are the closest thing in the pre-LLM literature to a testable checklist for teaming,
and they are what the sibling paper's T-tests actually resemble.

### 1.3 Situation awareness and team situation awareness — Endsley (1995); Salas et al. (1995)

**Endsley, M. R. (1995). "Toward a Theory of Situation Awareness in Dynamic Systems." *Human
Factors* 37(1): 32–64.** doi:10.1518/001872095779049543. Three levels: **perception** of elements,
**comprehension** of meaning, **projection** of future status. This is a theory of an *individual
operator's* awareness in a dynamic system — the source domain is aviation and air traffic control.

Team SA is a **separate** literature: **Salas, E., Prince, C., Baker, D. P. & Shrestha, L. (1995).
"Situation Awareness in Team Performance: Implications for Measurement and Training." *Human
Factors* 37(1): 123–136.** doi:10.1518/001872095779049525.

> `CORRECTION` The brief says "shared situation awareness" and cites the SA tradition. Endsley 1995
> does not supply shared or team SA; that is Salas et al. 1995 and later work. Attribute correctly.

> `CITE INSTEAD` For the ladder, the live source is **Lou, B., Lu, T., Raghu, T. S. & Zhang, Y.
> (2026). "Visioning Human-Agentic AI Teaming: Continuity, Tension, and Future Research."
> arXiv:2603.04746, 5 Mar 2026.** They extend Team SA theory explicitly to agentic systems with
> "open-ended action trajectories, generative representations and outputs, and evolving objectives",
> and their framing is directly useful to the ladder: *"The central challenge of HAT is not whether
> humans and AI can agree in the moment, but whether they can remain aligned as futures are
> continuously generated, revised, enacted, and governed over time."* They also explicitly
> interrogate whether the stabilisation mechanisms of classical team theory "continue to function
> under adaptive autonomy" — which is the ladder's L4/L5 boundary question, asked by someone else,
> in March 2026.

### 1.4 The Big Five of teamwork — Salas, Sims & Burke (2005)

**Salas, E., Sims, D. E. & Burke, C. S. (2005). "Is there a 'Big Five' in Teamwork?" *Small Group
Research* 36(5): 555–599.** doi:10.1177/1046496405277134. Five core components — team leadership,
mutual performance monitoring, backup behaviour, adaptability, team orientation — plus three
coordinating mechanisms: shared mental models, closed-loop communication, mutual trust.

The brief's L4 criteria ("backup behaviours", "trust calibration", "shared situation awareness") are
lifted directly from this model.

> `BORROWED CEILING` The Big Five was synthesised **from studies of all-human teams**, 21 years ago.
> Every one of its constructs was operationalised against human behavioural markers. There is no
> validation of backup behaviour or mutual performance monitoring as measurable properties of an
> LLM agent team in any source found in this search. Carrying them over is an analogy, and the
> ladder should say so in the same sentence it uses them.
>
> The honest version is not to drop them — they are the best available decomposition — but to state
> that **each is an unmeasured hypothesis about agent teams and to specify the measurement.** The
> sibling paper's T4(b) test (does one agent detect that another's output is wrong without being
> told to look) is exactly the right operationalisation of backup behaviour, and it is unmeasured.
> That is a finding worth stating as an opportunity, not a caveat.

Two further sources worth having, both of which say the analogy is under-examined:
**O'Neill, T., McNeese, N., Barron, A. & Schelble, B. (2020). "Human–Autonomy Teaming: A Review and
Analysis of the Empirical Literature." *Human Factors*,** doi:10.1177/0018720820960865; and
**O'Neill, T. A., Flathmann, C., McNeese, N. J. & Salas, E. (2023). "Human-autonomy teaming: Need
for a guiding team-based framework?" *Computers in Human Behavior*,** doi:10.1016/j.chb.2023.107762.

### 1.5 Team composition taxonomies — Wildman et al. (2012)

**Wildman, J. L., Thayer, A. L., Rosen, M. A., Salas, E., Mathieu, J. E. & Rayne, S. R. (2012).
"Task Types and Team-Level Attributes: Synthesis of Team Classification Literature." *Human Resource
Development Review* 11(1): 97–129.** doi:10.1177/1534484311417561 (published online 2011).

This is correctly attributed in the brief. It is a synthesis of prior team-classification schemes
into task types crossed with team-level attributes. It is an HRD-literature synthesis about human
work teams, with no agent content.

> `CITE INSTEAD / ALONGSIDE` The 2026 successor exists and is directly on point:
> **Hughes, N. & Habli, I. (2026). "What Types of Human-AI Teams Exist?" arXiv:2607.02198,
> 2 Jul 2026.** They analyse 53 human-AI teaming papers and cluster them into five team types —
> **AI Assistant, Ad-hoc Dependency, Ad-hoc Forced Dependency, Paired Equanimity, Group
> Equanimity** — using psychological taxonomies of teaming, and their conclusion is a warning the
> ladder paper should quote: *"there are multiple disparate team types studied under the same
> definition. In turn, this raises the question of whether insights are truly transferable between
> papers."* That is an argument **for** a ladder, from three weeks ago, and it is the best available
> justification for the whole project.

### 1.6 Task interdependence, and Interdependence Theory — two different things

The brief runs these together. They are unrelated literatures.

- **Task interdependence** (pooled / sequential / reciprocal) is **Thompson, J. D. (1967).
  *Organizations in Action*. McGraw-Hill**, extended with a fourth "team" mode by **Van de Ven,
  A. H., Delbecq, A. L. & Koenig, R. (1976). "Determinants of Coordination Modes within
  Organizations." *American Sociological Review* 41(2): 322–338,** doi:10.2307/2094477. This is
  organisational sociology about workflow structure.
- **Interdependence Theory** is **Thibaut, J. W. & Kelley, H. H. (1959). *The Social Psychology of
  Groups*. Wiley.** It is a theory of **outcome** interdependence in social relationships — payoff
  matrices, comparison levels, comparison level for alternatives. It is not about task structure at
  all.

> `CORRECTION` The brief's L3 criterion ("sequential/reciprocal interdependence") is Thompson 1967 /
> Van de Ven 1976, not Interdependence Theory. If the ladder cites "Interdependence Theory" for
> task structure, it is citing the wrong book.

The right agent-specific source is **Johnson, M., Bradshaw, J. M., Feltovich, P. J., Jonker, C.,
van Riemsdijk, B. & Sierhuis, M. (2014). "Coactive Design: Designing Support for Interdependence in
Joint Activity." *Journal of Human-Robot Interaction* 3(1): 43–69,** doi:10.5898/JHRI.3.1.Johnson —
and its statement of thesis, **"The Fundamental Principle of Coactive Design: Interdependence Must
Shape Autonomy" (2011),** doi:10.1007/978-3-642-21268-0_10, plus **"Beyond Cooperative Robotics: The
Central Role of Interdependence in Coactive Design," *IEEE Intelligent Systems* 26(3), 2011,**
doi:10.1109/MIS.2011.47.

> This one cuts against the ladder and should be engaged rather than cited decoratively. Coactive
> Design's explicit argument is that **levels-of-autonomy framings are the wrong abstraction**,
> because what matters is the interdependence structure of the joint activity, which is not
> one-dimensional and does not increase monotonically. The ladder paper is stronger if it answers
> this directly. `INFERENCE` The available answer is that the ladder does not score autonomy — it
> scores *who authored the interdependence structure*, which is a Coactive-Design-compatible
> question and is what the harness-synthesis criterion actually asks.

### 1.7 The 2×2 of agency × interaction intensity — not found as described

No source proposing a 2×2 of *agency* against *interaction intensity* was found in arXiv abstracts
or Crossref bibliographic search.

The closest published 2×2 is **Shneiderman, B. (2020). "Human-Centered Artificial Intelligence:
Reliable, Safe & Trustworthy." *International Journal of Human–Computer Interaction* 36(6):
495–504,** doi:10.1080/10447318.2020.1741118, developed at book length as the "Two-Dimensional HCAI
Framework" in **Shneiderman, B. (2022). *Human-Centered AI*. Oxford University Press,**
doi:10.1093/oso/9780192845290.003.0008. Its axes are **human control** and **computer automation**,
and its explicit thesis — stated in the chapter titled "Rising above the Levels of Automation" — is
that the two are **not** a trade-off, so that high-control/high-automation is an attainable quadrant
rather than a contradiction.

> `NOT FOUND` If the owner's 2×2 is Shneiderman's, the axes should be renamed to his and the
> anti-trade-off claim adopted, because it supports the ladder's position. If it is a different
> framework, I could not locate it and the ladder should not cite it. **I did not construct a
> plausible citation.**

### 1.8 The T⁴ process model — not found

No "T⁴ process model" of teaming was found in arXiv title/abstract search or in Crossref
bibliographic search under any of the phrasings tried (T4 + teaming, four-T model, task/team/
technology/time, four-phase HAT process model).

Candidates that are *not* it but may be what was half-remembered:

- **Marks, M. A., Mathieu, J. E. & Zaccaro, S. J. (2001). "A Temporally Based Framework and Taxonomy
  of Team Processes." *Academy of Management Review* 26(3): 356–376,** doi:10.2307/259182 — the
  canonical team *process* model: transition phase, action phase, interpersonal processes. If the
  ladder wants a process model of teaming over time, this is the real one.
- **Demir, M., Cooke, N. J. & Amazeen, P. G. (2018). "A conceptual model of team dynamical behaviors
  and performance in human-autonomy teaming." *Cognitive Systems Research*,**
  doi:10.1016/j.cogsys.2018.07.029.
- Note: `papers/sophistication-ladder.md` (a sibling agent's file) uses "T4" as its own test
  numbering (T1–T11). That is unrelated to the brief's "T⁴ process model" and the two should not be
  conflated in the final paper.

> `NOT FOUND` Reported as not found. Do not cite a T⁴ process model.

### 1.9 Summary of the provenance audit

| Framework in the brief | Real source | Year | Domain it was built for | Verdict |
|---|---|---|---|---|
| Levels of automation | Sheridan & Verplank, ONR tech report | 1978 | Undersea teleoperation | Exists; borrowed ceiling; 1-D ladder misstates the successor |
| Types × levels of automation | Parasuraman, Sheridan & Wickens, *IEEE T-SMC-A* | 2000 | Aviation / process control | Exists; **argues against** one-dimensional levels |
| Joint cognitive systems | Hollnagel & Woods, *IJMMS*; CRC | 1983 / 2005 | Process control, safety | Exists; **not a rung** — a unit of analysis |
| Situation awareness | Endsley, *Human Factors* | 1995 | Aviation, ATC | Exists; individual SA only |
| Team situation awareness | Salas, Prince, Baker & Shrestha, *Human Factors* | 1995 | Aircrew | Exists; misattributed to Endsley in the brief |
| Big Five of teamwork | Salas, Sims & Burke, *Small Group Research* | 2005 | All-human teams | Exists; borrowed ceiling, unvalidated on agent teams |
| Team taxonomy | Wildman et al., *HRD Review* | 2012 (online 2011) | Human work teams | Exists; correctly attributed; superseded for HAT by Hughes & Habli 2026 |
| Task interdependence | Thompson; Van de Ven et al. | 1967 / 1976 | Organisational sociology | Exists; **misnamed** as Interdependence Theory |
| Interdependence Theory | Thibaut & Kelley | 1959 | Social psychology of dyads | Exists but is about *outcome* interdependence — wrong citation for task structure |
| 2×2 agency × interaction intensity | — | — | — | **Not found.** Closest is Shneiderman's 2-D HCAI framework (2020/2022) |
| T⁴ process model | — | — | — | **Not found** |

---

## 2. The 2026 HAT literature — the material that should carry the paper

This is the section the ladder paper should be built out of. Everything here is 2026 unless marked.

### 2.1 Frameworks and theory

- **Fourati, F., Schütze, H., Hüllermeier, E. & Gurevych, I. (2026). "The Boundaries of Automation:
  A Theory of Persistent Human Participation." arXiv:2607.21547, 23 Jul 2026.** The three-grounds
  argument. Full treatment in §3.
- **Cukurova, M. (2026). "What do you mean by human-AI collaboration: Prerequisite functions and the
  affordances needed to achieve it." arXiv:2606.15509, 13 Jun 2026** (handbook chapter). A
  **five-level diagnostic taxonomy of human-AI teaming**. Full treatment in §4. Primary source for
  the taxonomy is cited there as **Cukurova, M., Zhou, Q., Suraworachet, W. & Bulathwela, S. (2026).
  "Crossing the co-reasoning frontier: a diagnostic taxonomy and a working architecture for
  synergistic human–AI teaming." Manuscript under review**, with earlier preprint
  **arXiv:2511.19580**.
- **Lou, B., Lu, T., Raghu, T. S. & Zhang, Y. (2026). "Visioning Human-Agentic AI Teaming."
  arXiv:2603.04746, 5 Mar 2026.** Team SA extended to agentic systems; adaptive autonomy as the
  stress test. See §1.3.
- **Hughes, N. & Habli, I. (2026). "What Types of Human-AI Teams Exist?" arXiv:2607.02198,
  2 Jul 2026.** Five empirically derived team clusters from 53 papers. See §1.5.
- **Samu, M. S. S. et al. (2026). "AI as Teammate or Tool? A Review of Human-AI Interaction in
  Decision Support." arXiv:2602.15865, 26 Jan 2026.** The tool/teammate distinction across
  interaction design, trust calibration, collaborative frameworks. Relevant to the L1/L4 boundary.
- **Yao, B., Chen, C., Wang, A. Y., Wu, S. T. & Li, T. J.-J. (2026). "From Human-Human Collaboration
  to Human-Agent Collaboration: A Vision, Design Philosophy, and an Empirical Framework."
  arXiv:2602.05987, 5 Feb 2026.** Argues LLM agents should be designed to resemble *remote human
  collaborators*, so that decades of CSCW findings become applicable. Directly relevant to L5.
- Pre-2026 but still the best review of the adaptive-teaming process: **Wang, M., Wu, J., Ma, S.,
  Li, N. & Zhang, P. (2025). "Adaptive Human-Agent Teaming: A Review of Empirical Studies from the
  Process Dynamics Perspective." arXiv:2504.10918, 15 Apr 2025.**

### 2.2 Autonomy levels, permission, and accountability

- **Zheng, H., Dong, Q., Depena, R. K., Bhatia, J. D., Xiao, F. & Xu, P. (2026). "Separating
  Capability from Permission: A Governance Framework for Agentic AI Autonomy Levels."
  arXiv:2607.23438, 26 Jul 2026.** Separates **Allowed Autonomy Levels (AAL)** from **Autonomous
  Capability Levels (ACL)**, over five levels — *reactive execution, decision support, supervised
  action, goal-directed autonomy, delegated operational authority* — and demonstrates a deployed
  enterprise data-engineering agent "assessed at a high capability level [that] can be deliberately
  constrained to a lower allowed autonomy based on risk, reversibility, and organizational
  readiness." This is the published version of the repo's quality/accountability separation, four
  days before this file was written.
- **Feng, K. J. K., McDonald, D. W. & Zhang, A. X. (2025). "Levels of Autonomy for AI Agents."
  arXiv:2506.12469, 14 Jun 2025 (rev. 28 Jul 2025);** published in the Knight First Amendment
  Institute's *AI and Democratic Freedoms* essay series. Five levels keyed to the **human's** role:
  *operator, collaborator, consultant, approver, observer.* Treats autonomy as "a deliberate design
  decision, separate from its capability and operational environment," and proposes AI autonomy
  certificates.
- **Shahid, A., Suttie, G. & Black, P. (2026). "Collaborative Human-Agent Protocol (CHAP)."
  arXiv:2606.09751, 8 Jun 2026 (rev. 20 Jun).** The multi-human multi-agent piece. Its framing is
  exactly the repo's: *"Production deployments are no longer one human supervising one model. They
  are multi-human, multi-agent collaborations that cross teams, time zones, and trust boundaries."*
  Its design premise is the repo's accountability leg made concrete: *"When an agent drafts a
  response and a human edits it before it ships, the moment of human judgement is the most valuable
  signal in the system"* — recorded as a structured event with a diff, a rationale, and a content
  hash, and human approval as "a non-repudiable signed decision that can be replayed years later."
  Core: workspaces, participants, tasks, artefacts, append-only evidence log; profiles for review,
  routing, deliberation, handoff, identity, signatures, audit. Note the explicit gap it names: MCP
  standardises tool access, A2A standardises agent-to-agent, **neither defines the shared workspace
  in which humans and agents perform accountable work together.**

### 2.3 Adaptive autonomy, trust calibration, and the escalation decision

- **Ou, C. (2026). "Progressive Autonomy as Preference Learning: A Formalization of Trust Calibration
  for Agentic Tool Use." arXiv:2605.19151, 18 May 2026.** Formalises "when may an agent act
  autonomously vs. require approval" as preference learning: a policy gateway holding a
  Gaussian-process posterior over a latent human risk-tolerance function, updated by binary
  approve/deny feedback, escalating only when warranted. This is the ladder's L4 trust-calibration
  criterion given an actual mechanism, and it is the right citation for the brief's
  preference/taste refinement loop reducing the steering rate over time.
- **Luo, A. & Ding, J. (2026). "Nonuniformity Principle in Human-AI Coworking." arXiv:2607.16530,
  17 Jul 2026.** Where to place sparse oversight in a long workflow. Result: *"the optimal schedule
  places oversight stages with non-decreasing gaps along the workflow"* — checkpoints should widen
  as the run proceeds, not be uniform. Validated on two agent workflows (literature reviews,
  website construction). Directly usable by the repo's "notification with an override" design.
- **Webb, N. & Hunt, E. R. (2026). "Active Trust Management for Successful Human-Robot Teaming:
  Moving from a Trust Repair to a Trust Satisficing Perspective." arXiv:2607.13595, 15 Jul 2026.**
- **Dhanorkar, S., Passi, S. & Vorvoreanu, M. (2026). "Human oversight of agentic systems in
  practice." arXiv:2606.05391, 3 Jun 2026.** Interviews with 17 experienced developers using
  software agents. Four emergent forms of oversight work: **a priori control, co-planning, real-time
  monitoring, post hoc review** — and the finding that *"oversight work is not only reactive and
  retrospective, as portrayed in existing research, but also preventative and proactive."* Named
  challenge: difficulty reviewing agent-generated code; observed heuristic: using test results as a
  proxy guarantee of correctness.
- **Samadi, M. A. et al. (2026). "TRAIL: A Platform for Configurable Human–AI Teaming Experiments."
  arXiv:2607.12180, 13 Jul 2026.** Infrastructure for running the experiments the ladder says are
  missing.

### 2.4 Multi-human, multi-agent, and shared cognition

- **Guan, Z. & Rieh, S. Y. (2026). "Envisioning Sensemaking in Multi-Human, Multi-Agent Collaborative
  Knowledge Work." arXiv:2606.09840, 23 Apr 2026.**
- **Kotalwar, N., Das, R. & Rose, C. (2026). "Searching for Synergy in Shared Workspace Human-AI
  Collaboration." arXiv:2606.18413, 16 Jun 2026.** Simulated shared-workspace teams in
  Collaborative Gym on DiscoveryBench tasks, varying team composition and collaboration structure.
- **Kowalyshyn, K. & Scheutz, M. (2026). "Are you with me? A Framework for Detecting Mental Model
  Discrepancies in Task-Based Team Dialogues." arXiv:2605.03149, 4 May 2026.** Operationalises
  shared-mental-model divergence as a detectable event — the measurable version of the ladder's
  "evolving shared mental models" at L5.
- **Storey, M.-A. (2026). "From Technical Debt to Cognitive and Intent Debt: Rethinking Software
  Health in the Age of AI." arXiv:2603.22106, 23 Mar 2026.** Names **cognitive debt** (erosion of
  shared understanding across a team) and **intent debt** (absence of externalised rationale that
  developers *and AI agents* need to work safely with code). Cuts both ways for the repo: it is a
  cost of sparse human contact, and it is an argument for the repo's decision-log artifact.

### 2.5 The SDLC-scope evidence

- **Armesto, M. & Kolb, C. (2026). "Orchestrating Human-AI Software Delivery: A Retrospective
  Longitudinal Field Study of Three Software Modernization Programs." arXiv:2603.20028,
  20 Mar 2026.** The only found study operating at the repo's declared unit of autonomy — a
  platform (Chiron) coordinating humans and agents across **analysis, planning, implementation,
  validation**. Three real programs (~30k LOC COBOL banking migration; ~400k LOC accounting
  modernisation; ~30k LOC .NET/Angular mortgage modernisation), five configurations (baseline +
  V1–V4). Reported at baseline staffing: portfolio duration 36.0 → 9.3 summed project-weeks; raw
  effort 1,080 → 232.5 person-days; senior-equivalent effort 1,080 → 139.5 SEE-days;
  validation-stage issues 8.03 → 2.09 per 100 tasks; first-release coverage 77.0% → 90.5%. Their
  conclusion is the repo's harness thesis in industrial form: *"the largest gains appear when AI is
  embedded in an orchestrated workflow rather than deployed as an isolated coding assistant."*
  Caveat to state: retrospective, single-vendor, first-party, no control for selection or learning
  effects across V1–V4.
- **Tang, Y. & Runkler, T. (2026). "LLM-Based Agentic Systems for Software Engineering: Challenges
  and Opportunities." arXiv:2601.09822, 14 Jan 2026.** Concept review across the SDLC.
- **De La Cruz, E. (2026). "From Code-Centric to Intent-Centric Software Engineering."
  arXiv:2605.11027, 10 May 2026.** Thematic analysis of engineering accountability under agentic
  systems.

---

## 3. The three durable reasons — source verified, with two corrections

**Source found and confirmed. It is:**

> **Fourati, F., Schütze, H., Hüllermeier, E. & Gurevych, I. (2026). "The Boundaries of Automation:
> A Theory of Persistent Human Participation." arXiv:2607.21547, submitted 23 July 2026.**

The tripartite structure is exactly as the brief describes it. From the abstract, verbatim:

> "Rather than asking how far automation can extend, we ask where its conceptual limits lie and
> argue that human participation may persist even with highly capable AI systems for three distinct
> reasons. **Technical or complementarity grounds** arise when humans contribute capabilities or
> perspectives unavailable to AI. **Normative or developmental grounds** arise when participation
> itself is valuable for human agency or learning. Most importantly, **emergence grounds** arise
> from target emergence: in some activities, the target is not fully specified in advance but
> instead emerges through the interaction itself. In these cases, human participation is not merely
> a means of improving execution but is **constitutive of the target being produced**. Human–AI
> co-construction, understood as the joint production of outcomes by humans and AI systems, is
> therefore not simply a temporary response to imperfect AI, but a persistent feature of activities
> whose objectives emerge through participation."

The paper's stated central claim:

> "Human–AI co-construction systems may remain necessary not only because AI systems have technical
> limitations, but because, in some tasks, the target becomes determinate only through interaction."

### 3.1 Table 1 of the paper — and the correction it forces

Fourati et al. score the three grounds on three questions. Reproduced from the paper:

| Ground | AI-capability independent? | Participation-value independent? | **Persists as AI improves?** |
|---|---|---|---|
| Technical or complementarity | No | Yes | **No** † |
| Normative or developmental | Yes | No | **Yes** ‡ |
| Emergence | Yes | Yes | **Yes** |

† "Unless some technical limitations or beneficial human–AI differences persist despite continued AI
progress."
‡ "Assuming humans continue to value participation, though what they seek to learn or experience may
shift."

> `CORRECTION` **The brief says "only the third survives the strong claim." The source says two of
> three survive.** Under Fourati et al., the capability claim defeats **exactly one** ground —
> technical/complementarity. Normative/developmental persists explicitly, and emergence persists.
>
> The brief's underlying point is nevertheless correct and is *better* stated in the source's own
> terms: **the strong claim removes the only ground that was ever about output quality.** What
> remains is a ground about accountability, agency and learning, and a ground about target
> formation. The sentence the repo wants is not "only emergence survives" — that is falsifiable
> against the source and a reviewer will catch it — but:
>
> > *If the model is better at taste and engineering, complementarity is the only one of the three
> > grounds that the capability claim defeats. Human-in-the-loop then survives on two grounds,
> > neither of which is a quality mechanism: accountability/agency, and target emergence.*

### 3.2 Accountability *is* in the normative ground — the brief has this right

Confirmed against the full text. Fourati et al., §2, second category:

> "In high-stakes domains, people may need to inspect, contest, or authorize outcomes for which they
> remain accountable [Bengio et al., 2026]. For example, a physician may rely on an AI system to
> recommend appropriate treatments but still need to review and authorize the recommendation because
> responsibility for the clinical decision remains with the physician."

So the brief's gloss of normative/developmental as covering "agency, learning, accountability" is
supported by the source. Good.

### 3.3 Two things in the source the repo needs to know

**(a) The complementarity example is literal taste.** Fourati et al.'s illustration of durable
complementarity is food-product development: the AI proposes chemically promising formulations while
humans "contribute embodied sensory capacities such as taste, smell, and texture perception."

> `WATCH THE EQUIVOCATION` The repo's central claim is about *taste* in the aesthetic-judgment sense.
> The literature's most robust complementarity case is *taste* in the gustatory sense. These are
> different claims and a hostile reader will exploit the overlap. State which one is being asserted.

Note also that Fourati et al. themselves do **not** treat complementarity as durable: "we do not
regard it as a decisive basis for the long-term persistence of human participation. Differences in
the design or developmental histories of humans and AI systems need not remain useful over time."
That is the repo's position, published, by the same authors the repo is citing.

**(b) The paper anticipates and answers the repo's operating model directly.** §5 of Fourati et al.
raises, as an objection to its own theory, precisely the design the brief specifies — an AI that
predicts the target the human would eventually endorse and presents it with reasons, instead of
running an extended interaction. This is the single most important passage in the source for this
repo, and it is not a refutation of the repo's design but a reframing of it:

> "The system would need not only to infer a target that the participant would eventually endorse,
> but also somehow to reproduce or successfully substitute for the process through which that target
> becomes endorsable. However, if the explanation changes the participant's evaluative state in ways
> that shape which target the participant ultimately accepts, then the explanation itself functions
> as part of the target-formation process. … In such a case, **co-construction has not disappeared;
> it has been compressed into a single persuasive exchange.**"

And earlier, the coffee-shop example: even a *correctly predicted* target may be rejected "not
because the predicted target is inaccurate, but because the comparisons, discoveries, and revisions
through which that target would have become compelling have not occurred."

> `THIS IS THE STRONGEST AVAILABLE FRAMING FOR THE REPO'S OWN THESIS.` The 3–5 differentiated
> packages are not the abolition of human participation. They are **co-construction compressed into
> one exchange** — and on Fourati's account that is a legitimate move whose success condition is
> stated precisely: the option set must "perform the work through which the target becomes
> endorsable." That is a *design requirement on the option set*, derived from theory, and it is
> exactly the brief's claim that "the option set is the product surface" and that badly
> differentiated packages collapse the model into rubber-stamping. The repo should adopt this
> language. It converts an assertion into a derived requirement.
>
> Fourati et al. also extend the emergence point to multi-participant settings explicitly: "when the
> relevant individual or collective target is not fully determined in advance, capable AI cannot
> straightforwardly replace the interaction."

**Also worth extracting:** Fourati et al. cite the frontier-capability trend as live, not pending —
"Kwa et al. [2026] argue that frontier AI systems are extending the duration and complexity of
software tasks they can complete autonomously through improvements in reliability, tool use,
adaptive correction, and long-horizon planning." `CAVEAT` I could not confirm a distinct 2026 Kwa et
al.; the paper I located is **Kwa, T. et al., "Measuring AI Ability to Complete Long Software
Tasks," arXiv:2503.14499**, first posted 18 Mar 2025 and revised through v4. If the ladder paper
cites the time-horizon trend, cite the arXiv record and its version date, not Fourati's secondhand
year.

---

## 4. Has anyone published this ladder already? Yes — mostly

This is the least comfortable section and the most useful one. **The rung structure of L1–L6 is
substantially duplicated in the published literature, in at least four independent places, two of
them from 2026.** Two elements are not, and those are where the contribution is.

### 4.1 Crowley et al. (2023) — the five-level hierarchy of collaborative AI

**Crowley, J. L., Coutaz, J., Grosinger, J., Vázquez-Salceda, J., Angulo, C., Sanfeliu, A., Iocchi,
L. & Cohn, A. G. (2023). "A Hierarchical Framework for Collaborative Artificial Intelligence."
*IEEE Pervasive Computing* 22(1): 9–18.** doi:10.1109/MPRV.2022.3208321; preprint arXiv:2212.08659.

Levels, in the authors' words: **reactive** (sensori-motor), **situational** (spatio-temporal),
**operational** (task-oriented), **praxical** (experience-based), and **creative**. "Each level
building on capabilities provided by lower levels."

- *Reactive*: tightly-coupled interaction on the human sensori-motor timescale.
- *Situational*: interaction "mediated by shared awareness of situation"; requires a shared situation
  model with a common vocabulary for entities, relations and situations.
- *Operational*: planning and execution of tasks; **"Operational collaboration requires sharing
  authority"** — strictly hierarchical, or by primary-authority-per-domain protocol with delegation,
  or shared equally.
- *Praxical*: exchange of knowledge about actions and procedures acquired through experience;
  includes "learning to act so as to please a partner."
- *Creative*: "two or more partners work together to solve a problem or create an original
  artifact… each partner evaluates the comprehension and analysis of other partners in order to
  offer constructive criticism or to reinforce and build on emerging insights… a form of creative
  resonance emerges."

That last is the brief's L6 in all but name, published in January 2023.

### 4.2 Cukurova (2026) — the five-level diagnostic taxonomy of human-AI teaming

**Cukurova, M. (2026). arXiv:2606.15509, 13 Jun 2026**, re-grounding Crowley et al. and citing as
primary source **Cukurova, Zhou, Suraworachet & Bulathwela (2026), "Crossing the co-reasoning
frontier"** (under review; preprint arXiv:2511.19580).

Levels, defined by **the incremental affordances a system exhibits**, coded from observable
behaviour ("does the system do X?", not "does the system contain X?"), each adding exactly one
affordance over the level below:

| Level | New affordance | Interaction type | Definition (condensed from source) |
|---|---|---|---|
| **Transactional** | — (floor) | querying | Discrete actions in direct response to requests. No retained context, no governing parameters, no user model. "An outsourcer of effort, not a partner in cognition." |
| **Situational** | + shared state | monitoring | An interpreted representation of the situation the user can act on. "Provides awareness, not action." |
| **Operational** | + shared goal | governing | User-set goals/plans/parameters govern behaviour across an extended task. "The AI's task-level beliefs are not yet at stake." |
| **Praxical** | + asymmetric learning | adapting | System durably updates internal models from user feedback — but "adaptation remains asymmetric… the system defers, absorbing corrections without an independent evaluative stance." |
| **Synergistic** | + symmetric learning and joint reasoning | co-reasoning | AI maintains its own task-level hypotheses, justifications and uncertainties, revises them in response to the user's *reasons*, and surfaces revisions for challenge. "Both parties revise beliefs about the task, not only about the partner." |

The synergistic level's three prerequisite functions, verbatim in substance: (1) **an inspectable
task-level epistemic state** that is "constitutive of the system's behaviour rather than a post-hoc
narrative bolted on"; (2) **a reason-keyed revision trigger** — "revision must fire on arguments, be
explicitly surfaced as revision, and be withheld when the reasons do not warrant change";
(3) **revision authority** — "the epistemic standing to challenge the partner's reasons with reasons
of its own, and to update only when the argument warrants (with the human's final authority
preserved)."

Two statements from this paper land directly on the repo's thesis:

> **On the harness being the blocker** (from the abstract): the chapter "derives the functions an AI
> system must possess for collaboration to be achievable, **argues that most of these are present-day
> engineering choices rather than capabilities to be awaited**."

> **On "the highest reliable level, not the highest label"**: "the taxonomy is a map of affordances,
> not a quality ranking so higher is not uniformly better. Co-reasoning is costly in attention, time,
> and trust, and many tasks rightly belong at the transactional or operational level. … Aiming for
> co-reasoning in every interaction would be a design error."

> `THE OWNER'S TWO CENTRAL METHODOLOGICAL CLAIMS ARE ALREADY PUBLISHED.` The diagnosis that the
> blocker is engineering rather than model capability, and the rule that the right level is the
> highest one that is warranted rather than the highest label, are both stated in Cukurova (2026),
> six weeks before this brief. **This is good news and should be presented as such.** Independent
> arrival at the same diagnosis from a different field (learning sciences) is corroboration. Citing
> it costs the repo a novelty claim it should not have been making and buys it a much stronger
> position.

### 4.3 The other three ladders

- **Feng, McDonald & Zhang (2025)** — five levels keyed to the human's role: operator, collaborator,
  consultant, approver, observer. Autonomy as a design decision separate from capability.
- **Zheng et al. (2026)** — five levels: reactive execution, decision support, supervised action,
  goal-directed autonomy, delegated operational authority; AAL vs ACL.
- **Anderson, A. (2026). "The AI Codebase Maturity Model: From Assisted Coding to Fully Autonomous
  Systems." arXiv:2604.09388, 10 Apr 2026 (v2 27 Apr).** A **6-level** CMMI-inspired model in which
  "each level is defined by its **feedback loop topology** — the specific mechanisms that must exist
  before the next level becomes possible," validated by a 100-day experience report on a CNCF
  Kubernetes dashboard built with Claude Code (Opus) and GitHub Copilot, plus a multi-agent
  orchestration system claimed to realise "Level 6: full autonomy" (74 CI/CD workflows, 32 nightly
  test suites, 91% coverage, bug-to-fix under 30 minutes). Its central finding is a near-restatement
  of the repo's harness thesis: *"the intelligence of an AI-driven development system resides not in
  the AI model itself, but in the infrastructure of instructions, tests, metrics, and feedback loops
  that surround it. You cannot skip levels, and at each level, the thing that unlocks the next one is
  another feedback mechanism."* `CAVEAT` Single-author, single-project, self-reported, no external
  evaluation, and the Level 6 claim is a claim about the author's own product.
  `NOTE` The individual level names are not given on the abstract page and the PDF was not parsed;
  if the ladder paper compares rung-for-rung, someone should read the full text first.
- Adjacent, worth knowing: **Ye, X. et al. (2025). "Evaluating Medical LLMs by Levels of Autonomy."
  arXiv:2510.17764** (L0–L3 for clinical workflows).

### 4.4 Rung-by-rung: what L1–L6 duplicates

| Ladder | Nearest published equivalent |
|---|---|
| **L1 Tool / Command** | Cukurova *transactional*; Crowley *reactive*; Zheng *reactive execution*; Feng *operator* |
| **L2 Assistant** | Cukurova *situational*; Zheng *decision support*; Feng *collaborator / consultant*; Hughes & Habli *AI Assistant* cluster |
| **L3 Static Collaborator** | Cukurova *operational* ("requires sharing authority" — Crowley); Zheng *supervised action*; Feng *approver* |
| **L4 Adaptive Teammate** | Cukurova *praxical*; Zheng *goal-directed autonomy*; the adaptive-autonomy question in Lou et al. 2026; trust-calibration mechanism in Ou 2026 |
| **L5 Symbiotic / JCS** | Cukurova *synergistic* (co-reasoning); Crowley *creative*; Zheng *delegated operational authority*; CHAP's multi-human multi-agent workspace |
| **L6 Emergent Collective** | Crowley's "creative resonance"; Fourati's *target emergence*. **The thinnest prior art of the six** — no published ladder makes emergence a distinct rung with a test |

> **Verdict on the rungs: not novel.** Five ladders converge on a five-rung shape ending in
> co-reasoning / creative / delegated authority. The paper should say this in its own words, cite
> Crowley 2023 and Cukurova 2026 as the nearest neighbours, and stop presenting the rung sequence as
> a contribution.

### 4.5 What *is* new — precisely two things

**(1) The harness-synthesis criterion — genuinely novel as a ladder criterion.**

Nothing found in this search makes **who authored the harness** a level criterion. The five published
ladders score, respectively: affordances the system exhibits (Cukurova, Crowley), the human's role
(Feng), permitted authority (Zheng), and feedback-loop topology (Anderson). None asks whether the
sub-agent roster, debate protocol, verification strategy, skill set and escalation thresholds were
constructed by the system after researching this problem, or installed by a person before the problem
was described.

The claim that this is the real ceiling is *supported* by 2026 evidence, independently of the ladder:

- **Anderson 2026** — intelligence resides in the surrounding infrastructure, not the model.
- **Dhakal, A., Neupane, K. & Chaudhary, A. (2026). "Baselines Before Architecture: Evaluating Coding
  Agents for Autonomous Penetration Testing." arXiv:2607.13085, 13 Jul 2026.** Controlled study on
  the 104-task XBOW benchmark, motivated by exactly this confound: *"Because these systems often
  change both architecture and backbone model, it is difficult to tell how much performance comes
  from the harness rather than from the underlying model."*
- **Lee, H., Xu, J., Seely, J., Lee, D. & Zaharia, M. (2026). "Recursive Harness Self-Improvement."
  arXiv:2607.15524, 17 Jul 2026.** Model–harness co-evolution, harness-in-the-loop learning: harnesses
  as data-generating components, not inference-time scaffolds. The nearest published work to
  Amendment 2 — but note it is *evolution across runs*, i.e. the brief's weaker second-order case,
  not per-problem synthesis.
- **Wang, X. J. et al. (2026). "Knowledge-Centric Self-Improvement." arXiv:2607.19592, 21 Jul 2026.**
  Explicitly contrasts agent-centric improvement (prompts, workflows, **harnesses**, agent code) with
  a knowledge-centric alternative, on the grounds that agent-centric gains are "expensive to maintain
  and difficult to transfer."

> `NOVEL, WITH A CONDITION` The criterion is new. The empirical support that a fixed harness bounds
> a system is partial: Dhakal et al. show harness/model confounding, not a ceiling. The falsifiable
> version — *a system whose harness is fixed at author time cannot pass tests X and Y regardless of
> model* — is unstated and unmeasured in the literature. That is the paper's cheapest real result.

**(2) The composition of quality / accountability / emergence into one teaming ladder — partly new.**

The three separations exist individually and recently:

- quality vs. capability vs. emergence as *grounds for participation* — Fourati et al., 23 Jul 2026;
- capability vs. permitted authority, with accountability as the reason — Zheng et al., 26 Jul 2026;
- the accountable human decision as a first-class recorded artifact — CHAP, 8 Jun 2026.

`INFERENCE` No source found combines them into a single sophistication ladder such that a system's
level is determined by which of the three functions the human is still performing. That composition
is available and is a real contribution — but it is a *synthesis* claim, made three to seven weeks
after its three components were published, and it should be stated that way.

A third candidate, weaker: **whole-SDLC scope as the unit of autonomy.** Armesto & Kolb (2026) is the
only found work at that scope, and it keeps humans as orchestrators inside every stage. So the
*scope* is not novel; the claim that the human should be absent from all four stages is untested.

---

## 5. The strongest published counter-argument, at full strength

Stated from the sources, not paraphrased into weakness. Split by whether it is on-generation
evidence or dated history, because the repo's standing rule makes that distinction decisive.

### 5.1 The hardest fact: a 2026 frontier-model experiment where AI-led guidance collapses

**Hu, H., Marjieh, R., Collins, K. M., Li, C., Griffiths, T. L., Sucholutsky, I. & Jacoby, N. (2026).
"Why Human Guidance Matters in Collaborative Vibe Coding." arXiv:2602.10473, 11 Feb 2026 (v2 6 Mar
2026).** Cornell / Princeton / MIT / Cambridge / NYU.

- **Design.** Iterative vibe coding: a chain of 15 rounds in which a *selector* picks among candidate
  SVG outputs and an *instructor* writes the next natural-language instruction, with a code generator
  producing SVG. 10 reference images (animals), 3 repeats, 30 chains. Independent human evaluators
  rate similarity of the final output to the reference. 20 experiments, **737 human participants**.
- **Models.** Code generator throughout: **GPT-5**. Instructor/selector in the AI-led conditions:
  **GPT-5**, and in replication, **Claude Opus 4.5** and **Gemini 3 Pro**. These are current-generation
  frontier models. **This finding cannot be dismissed as pre-generation literature.**
- **Results.** Round 1: humans and AI indistinguishable (Δ = .06, p = .304, d = .08). Round 15:
  humans far ahead (Δ = 1.01, p < .001, **d = 1.49**). Human-led similarity *rises* across rounds
  (r = .25, 95% CI [.16, .33]; +23.4% relative improvement); AI-led similarity *falls* (r = −.23,
  95% CI [−.31, −.13]). Replications: Claude M = 2.25 [1.93, 2.59], r = .02 [−.14, .18]; Gemini
  M = 1.81 [1.63, 2.01], r = .02-equivalent flat — both below human-led, both with no improvement
  across rounds. An asocial control (10 participants each running 3 full chains alone) performs
  essentially identically to the human-led group, ruling out collective-intelligence explanations:
  the gain is human-guided iterative refinement, not group diversity.
- **The self-evaluation finding, which is the sharpest part.** With GPT-5 as evaluator, AI evaluators
  rated everything higher than humans did (Δ = 2.083, p < .001, **d = 2.640**) and **could not
  discriminate human-led from AI-led outputs** (Δ = −.06, p = .899, d = −.08) where human evaluators
  clearly could (Δ = .68, p < .001, d = .91). In early iterations AI evaluators **preferred their own
  pipeline's outputs** (Δ = .34, p < .001, d = .49).
- **Mechanism.** Human instructions were short, goal-directed, and reused a shared task-oriented
  vocabulary across targets (single dense semantic cluster under UMAP). AI instructions were long,
  exhaustively descriptive, and split into target-specific clusters — the model treated each target as
  a fresh description problem rather than applying a transferable refinement strategy.

**This is the strongest published attack on the repo's thesis and it must be stated at this strength.**
It is a direct, well-powered, on-generation, three-model test of "let the model set the high-level
direction and let the human just pick", on a task that is substantially about visual taste, and the
model-led loop *degrades over iterations* while the human-led loop improves. The evaluator result also
directly contradicts the assumption that a model can serve as its own taste judge.

**Where it does not reach, stated honestly rather than as a dismissal:**

1. The **target is given**. Participants match a supplied reference image. This is exactly the
   non-emergent case — Fourati's target-emergence ground is switched off by construction, and so is
   the repo's claim that the model should *research and define* the target.
2. The **harness is fixed and minimal**: one model, one loop, no research stage, no mining, no
   sub-agent debate, no external verifier, no harness synthesis. It measures a naive AI-led loop.
   `INFERENCE` That is precisely the configuration the repo predicts will fail, and the observed
   failure mode — no transferable strategy, per-target re-description, no convergence — is a
   scaffolding failure, not obviously a capability failure. **The study is therefore evidence for the
   harness thesis and against naive AI-led loops simultaneously.** The ladder paper should say both.
3. Domain is SVG image replication, not an SDLC.

> `THE TEST THIS HANDS THE REPO.` Re-run the Hu et al. AI-led condition with a synthesised harness —
> research stage, explicit refinement strategy carried across targets, an external (non-self)
> evaluator, debate between instructor candidates — and see whether the negative slope reverses. That
> is a cheap, direct, pre-specified falsification test of the repo's central claim, against a
> published human baseline. Nobody has run it.

### 5.2 The theoretical bound: complementarity is not free

**Guo, D., Wu, J. & Yiu, S.-M. (2026). "When Can Human-AI Teams Outperform Individuals? Tight Bounds
with Impossibility Guarantees." arXiv:2605.08710, 9 May 2026.** Opens by noting that "Human-AI teams
fail to outperform their best member in 70% of studies" (the underlying corpus is not cited in the
abstract; the standard source for this class of claim is Vaccaro et al. 2024, §5.5). Four results:
a **complementarity theorem** — teams beat individuals iff error correlation ρ_HM falls below a
critical ρ\*; **minimax bounds** scaling with the square root of the difference in metacognitive
sensitivity; an **impossibility guarantee** — no confidence-based aggregation rule achieves
complementarity when ρ_HM > ρ\*; and a multi-class generalisation ρ\*_K ≈ ρ\*/√(K−1). Validated
against ImageNet-16H (R = 0.94) and CIFAR-10H (R = 0.91).

> `TRANSFER CAVEAT — STATE IT` The theorem is about **confidence-based aggregation of predictions**
> and is validated on image-classification benchmarks. Software engineering and design taste are not
> confidence-weighted label aggregation. Applying this bound to an SDLC agent team is an analogy, and
> a weaker one than it looks. The *directional* lesson does transfer and is worth keeping: as models
> improve, human and model errors become more correlated in exactly the regions where the human would
> have helped, so "keep a human for quality" gets weaker as capability rises — which supports the
> repo, not its opponents.

### 5.3 The self-verification attack — the sharpest counter to L6 and to harness synthesis

Both on-generation, both July 2026, both hitting the self-scaffolding claim rather than model
capability.

- **Guo, D., Cao, C., Yuan, F., Wang, Y. & Wang, Y. (2026). "Self-Authored Verification Is Unreliable
  in Heuristic Self-Improving Agents." arXiv:2607.24300, 27 Jul 2026.** The structural problem stated
  exactly: *"The agent controls both the optimized object and its verifier. As a result, self-assigned
  scores can remain near perfect while real deployment performance degrades or stays low."*
- **Wang, S., Qian, P., Lin, Y., Xu, J. & Chen, Y. (2026). "Phantom Guardrails: When Self-Improving
  Agent Harnesses Fix Failures That Never Happened." arXiv:2607.13083, 13 Jul 2026.** Studies
  automated harness optimisation — an LLM proposer editing prompts, parsers, filters, validators and
  guardrails to eliminate observed failures — and shows the proposer **hallucinates failures that did
  not occur**, because "this process rarely asks first: was there a real failure?"

> **This is the most serious published objection to Amendment 2**, and it is not a capability
> objection that the standing rule can retire — it is a *closure* objection. A system that synthesises
> its own harness and grades its own harness has no external referent. The two papers together say
> the failure is observable today, in the exact operation the repo proposes to make first-class.
>
> `INFERENCE` The available answer is that harness synthesis requires an **externally grounded
> verifier** the agent did not author — tests it did not write, a benchmark it cannot edit, a human
> sign-off, or an adversarial agent under separate authorship. That is a design requirement the
> ladder should impose on any L5/L6 claim, and it is derivable from published 2026 evidence rather
> than from a prior about models being untrustworthy. Related: **Soni, D. (2026). "Falsifiable Release
> Gates for Self-Improving Systems." arXiv:2607.13070, 11 Jul 2026** — pre-declared machine-checkable
> acceptance suites plus standing invariants, as an answer to "safety claims for self-improving agent
> runtimes are almost always self-graded."

### 5.4 The oversight-decay finding — which cuts *for* the repo

**Yu, H., Liu, L., Jiang, X., Jia, Y., Wang, S., Qian, P. & Chen, Y. (2026). "Habituation at the Gate:
Rising Approval and Declining Scrutiny in Human Review of AI Agent Code." arXiv:2606.22721,
21 Jun 2026.** Longitudinal within-reviewer analysis on the AIDev dataset: **400 repeat reviewers,
11,429 reviews, seven months**, reviewing PRs from GitHub Copilot, Devin, OpenAI Codex and Cursor.

- Approval rate 30.1% → 36.8% (Wilcoxon signed-rank, p < 10⁻⁶); cumulative +14.5 percentage points
  from the first to the tenth decile of reviewer experience.
- Inline comment volume **−22%** (p = 0.0014); review latency **×3.5**; PR size stable (median flat).
- Human-submitted PR approval rates **declined** over the same period, serving as a control.
- Authors' interpretation: "reflexive habituation under growing workload rather than rational trust
  calibration alone."

> `READ THIS CAREFULLY — IT IS NOT A COUNTER-ARGUMENT.` This is a 2026, on-generation, large-N
> measurement showing that **the human review gate degrades as a quality mechanism under agent
> throughput.** It is the empirical version of the repo's claim that routing quality decisions
> through a human imports fault. The correct use is not defensive: it is the evidence that a
> mandatory human gate on agent output *is already not doing the quality job people believe it is
> doing*, which is exactly why the repo's separation of quality from accountability matters. Pair it
> with CHAP (§2.2): if the sign-off is an accountability artifact, habituation is tolerable; if it is
> claimed as a quality control, this measurement falsifies the claim.

### 5.5 Dated history — cite as history, never as a live constraint

Per the standing rule, each of these is listed with its generation and domain, and none is
admissible as evidence about Mythos-class systems.

| Source | Year | Domain / generation | Finding |
|---|---|---|---|
| Bainbridge, "Ironies of Automation," *Automatica* 19(6):775–779, doi:10.1016/0005-1098(83)90046-8 | **1983** | Industrial process control | Automating the easy parts leaves the human with the hardest residue and no practice at it |
| Endsley & Kiris, *Human Factors* 37(2):381–394, doi:10.1518/001872095779064555 | **1995** | Lab driving/navigation task | Out-of-the-loop performance problem; intermediate automation preserved SA better than full |
| Parasuraman & Manzey, *Human Factors* 52(3):381–410, doi:10.1177/0018720810376055 | **2010** | Diagnostic aids, process control | Complacency and automation bias as an attentional phenomenon |
| Onnasch, Wickens, Li & Manzey, *Human Factors* 56(3):476–488, doi:10.1177/0018720813501549 | **2014** (online 2013) | Meta-analysis of pre-LLM automation studies | The "lumberjack effect": higher automation improves routine performance and degrades failure-mode performance and SA |
| Endsley, "From Here to Autonomy," *Human Factors* 59(1):5–27, doi:10.1177/0018720816681350 | **2017** | Review of human-automation research | Same conclusion carried forward to autonomous systems |
| Vaccaro, Almaatouq & Malone, *Nature Human Behaviour*, doi:10.1038/s41562-024-02024-1 | **2024** | Meta-analysis, 106 experiments, pre-frontier-agent | Human-AI combinations on average performed worse than the better of human alone or AI alone |

> `HOW TO USE THESE.` All six describe **human failure modes under automation**, not model failure
> modes. That distinction is what makes them still relevant while the standing rule retires the
> capability literature: a 1983 finding about human vigilance decay is a finding about humans, and
> humans have not been upgraded. But every one of them was measured against automation that could not
> explain itself, could not be interrogated, and had no theory of the operator. The honest position
> is that **their mechanism is plausible and their magnitudes are not transferable**, and that Yu et
> al. 2026 (§5.4) is the on-generation replacement for all of them.
>
> Vaccaro et al. 2024 in particular is the citation an opponent will reach for, and it should be met
> head-on: its corpus predates frontier agents, and its own moderator analysis is about task type and
> baseline strength rather than about model generation. The repo's answer is not "that's old" — it is
> that its estimand is *average complementarity across a heterogeneous corpus*, which is not the
> estimand the repo cares about.

### 5.6 Other live 2026 objections worth acknowledging

- **Cohen, R., Feng, L., Bloch, A. & Kraus, S. (2026). "The Persuasion Paradox: When LLM Explanations
  Fail to Improve Human-AI Team Performance." arXiv:2604.03237, 31 Jan 2026.** Fluent explanations
  "systematically increase user confidence and reliance on AI without reliably improving, and in some
  cases undermining, task accuracy." Direct hit on the repo's option-presentation design: a
  well-argued options document may increase acceptance without improving decisions. The repo's
  "decisions per human-minute" metric would score this as success.
- **Zhu, C., Wang, X. & Zhang, W. (2026). "pAI-Econ-claude: A Gated Human-in-the-Loop Multi-Agent
  Architecture." arXiv:2607.21268, 23 Jul 2026.** The domain condition the repo has not addressed:
  tasks "for which no cheap, task-complete, machine-readable correctness signal exists". Where
  verification is not automatable, harness synthesis has nothing to close the loop on.
- **Caraeni, A., Shick, A. & Lan, A. (2026). "Cognitive Offloading in Agile Teams." arXiv:2604.13814,
  15 Apr 2026.** Controlled three-condition experiment (AI-only, human-only, hybrid) on sprint
  planning for a live client deliverable.
- **Storey (2026)** on cognitive and intent debt — §2.4.
- Position paper, dated: **Zou, H. P. et al. (2025). "A Call for Collaborative Intelligence: Why
  Human-Agent Systems Should Precede AI Autonomy." arXiv:2506.09420, 11 Jun 2025.** The explicit
  opposing position. Its stated grounds are reliability, transparency, and understanding actual
  requirements — the first two are capability claims from an earlier generation, and by the repo's
  own rule are inadmissible; the third is a target-emergence claim and survives.

---

## 6. Verdict — what the literature supports, what needs correcting

### 6.1 Supported, cite and keep

| Claim in the brief | Support |
|---|---|
| Three durable grounds for human participation: complementarity, normative/developmental, emergence | Fourati et al. 2026, arXiv:2607.21547 — exact tripartite structure, confirmed verbatim |
| Emergence is *constitutive*, not a means to better execution | Same, abstract and §2 |
| Accountability belongs with the normative ground, not with quality | Same, §2 second category, citing Bengio et al. 2026 |
| Human-in-the-loop as accountability mechanism separable from quality mechanism | Zheng et al. 2026 (AAL vs ACL); CHAP 2026 (signed, non-repudiable decisions) |
| The blocker is engineering, not model capability | Cukurova 2026 abstract, verbatim; Anderson 2026 ("intelligence resides… in the infrastructure") |
| "Highest level at which it remains reliable, not the highest label" | Cukurova 2026: "a map of affordances, not a quality ranking… higher is not uniformly better" |
| Dynamic runtime allocation distinguishes L4 from L3 | Crowley 2023 (operational collaboration "requires sharing authority"); Lou et al. 2026 on adaptive autonomy |
| Trust calibration is implementable, not aspirational | Ou 2026, arXiv:2605.19151 |
| Sparse, non-uniform human contact is optimisable | Luo & Ding 2026, arXiv:2607.16530 |
| Multi-human multi-agent is the live production shape | CHAP 2026; Guan & Rieh 2026 |
| The field's team types are incommensurable, so a ladder is needed | Hughes & Habli 2026 — the best available justification for the whole project |

### 6.2 Needs correction

1. **"Only emergence survives."** Fourati et al.'s Table 1 scores normative/developmental as
   persisting. Correct to: *complementarity is the only ground the capability claim defeats.* (§3.1)
2. **Joint Cognitive Systems is not a rung.** Hollnagel & Woods reject the function-allocation frame
   the ladder sits inside. Either rename L5 or state the departure explicitly. (§1.2)
3. **Parasuraman, Sheridan & Wickens (2000) argues against one-dimensional levels.** Score per stage
   or drop the citation. (§1.1)
4. **Interdependence Theory ≠ task interdependence.** Thompson 1967 / Van de Ven 1976 for
   pooled/sequential/reciprocal; Thibaut & Kelley 1959 is about outcome interdependence. And Coactive
   Design (Johnson et al. 2011/2014) argues autonomy levels are the wrong abstraction — engage it.
   (§1.6)
5. **Shared/team SA is Salas et al. 1995, not Endsley 1995.** Endsley 1995 is individual SA. (§1.3)
6. **The Big Five is a human-team model.** Backup behaviour and mutual performance monitoring are
   unvalidated on agent teams. Name the analogy and specify the measurement. (§1.4)
7. **The T⁴ process model could not be found.** Do not cite it. Marks, Mathieu & Zaccaro (2001) is
   the real team-process taxonomy if one is wanted. (§1.8)
8. **The 2×2 of agency × interaction intensity could not be found.** Shneiderman's 2-D HCAI framework
   is the closest published 2×2, with different axes and an explicitly anti-trade-off thesis. (§1.7)
9. **The rung sequence is not novel.** Crowley 2023 and Cukurova 2026 both publish five-level
   hierarchies ending in co-reasoning/creative. Concede this and claim the two things that are new.
   (§4)
10. **Kwa et al. is 2025, not 2026** — arXiv:2503.14499, revised through v4. Cite the record, not
    Fourati's secondhand year. (§3.3)

### 6.3 What to cite at each level

| Level | Primary | Supporting | Counter-evidence to answer |
|---|---|---|---|
| **L1 Tool / Command** | Cukurova 2026 *transactional* ("an outsourcer of effort, not a partner in cognition") | Crowley 2023 *reactive*; Zheng 2026 *reactive execution*; Sheridan & Verplank 1978 as dated origin only | — |
| **L2 Assistant** | Cukurova 2026 *situational* / *operational*; Hughes & Habli 2026 *AI Assistant* cluster | Feng et al. 2025 *collaborator/consultant*; Samu et al. 2026 (tool vs teammate) | Cukurova 2026: calling L2 "collaboration" is a category error |
| **L3 Static Collaborator** | Crowley 2023 *operational* — "requires sharing authority"; Zheng 2026 *supervised action* | Thompson 1967 / Van de Ven 1976 for interdependence modes; Klein et al. 2004 ten challenges | Johnson et al. 2011/2014: fixed allocation is the thing interdependence analysis is meant to replace |
| **L4 Adaptive Teammate** | Lou et al. 2026 (adaptive autonomy vs Team SA); Ou 2026 (trust calibration as preference learning) | Salas et al. 2005 Big Five **flagged as analogy**; Salas et al. 1995 team SA; Wang et al. 2025 adaptive-HAT review; Dhanorkar et al. 2026 (four forms of oversight work) | Yu et al. 2026 habituation — the gate decays; Kowalyshyn & Scheutz 2026 — shared mental models diverge measurably |
| **L5 Symbiotic / JCS** | Cukurova 2026 *synergistic* + its three prerequisite functions (inspectable epistemic state, reason-keyed revision trigger, revision authority); CHAP 2026 for the multi-human multi-agent workspace | Crowley 2023 *creative*; Hollnagel & Woods 2005 **as frame, not rung**; Yao et al. 2026; Luo & Ding 2026 for sparse contact scheduling; Armesto & Kolb 2026 for SDLC-scope evidence | Hu et al. 2026 — AI-led iterative guidance degrades across rounds with GPT-5 / Opus 4.5 / Gemini 3 Pro |
| **L6 Emergent Collective** | Fourati et al. 2026 target emergence, and the compression argument (§3.3b) | Crowley 2023 "creative resonance"; Fourati's multi-participant extension | Guo et al. 2026 self-authored verification; Wang et al. 2026 phantom guardrails; Guo, Wu & Yiu 2026 complementarity impossibility (with transfer caveat) |
| **Harness-synthesis criterion (cross-cutting)** | Anderson 2026 ACMM ("intelligence resides… in the infrastructure"); Lee et al. 2026 recursive harness self-improvement | Dhakal et al. 2026 harness-vs-model attribution; Wang et al. 2026 knowledge-centric self-improvement; Cukurova 2026 "present-day engineering choices rather than capabilities to be awaited" | Wang et al. 2026 phantom guardrails; Guo et al. 2026 self-authored verification; Soni 2026 falsifiable release gates as the mitigation |

### 6.4 The three cheapest open results

Each is a real experiment nobody has run, derivable from the gaps above.

1. **Re-run Hu et al. 2026's AI-led condition with a synthesised harness** (research stage, transferable
   refinement strategy, externally-authored evaluator, instructor debate) and test whether the
   negative across-round slope reverses. Published human baseline already exists.
2. **Measure backup behaviour in an agent team** — inject a plausible-but-wrong output and test
   whether another agent detects it unprompted. The Big Five's central L4 construct, 21 years old,
   never measured on agent teams.
3. **Test the fixed-harness ceiling as a falsifiable claim** — pre-register that a system whose
   harness is author-time-fixed cannot pass a named test regardless of backbone model, then vary
   backbone and harness independently on the Dhakal et al. protocol.

---

## 7. Bibliography of everything retrieved for this file

**2026 — the live literature**

- Fourati, F., Schütze, H., Hüllermeier, E. & Gurevych, I. *The Boundaries of Automation: A Theory of Persistent Human Participation.* arXiv:2607.21547, 23 Jul 2026.
- Cukurova, M. *What do you mean by human-AI collaboration: Prerequisite functions and the affordances needed to achieve it.* arXiv:2606.15509, 13 Jun 2026.
- Cukurova, M., Zhou, Q., Suraworachet, W. & Bulathwela, S. *Crossing the co-reasoning frontier.* Manuscript under review, 2026. Earlier preprint arXiv:2511.19580.
- Lou, B., Lu, T., Raghu, T. S. & Zhang, Y. *Visioning Human-Agentic AI Teaming.* arXiv:2603.04746, 5 Mar 2026.
- Hughes, N. & Habli, I. *What Types of Human-AI Teams Exist?* arXiv:2607.02198, 2 Jul 2026.
- Zheng, H. et al. *Separating Capability from Permission.* arXiv:2607.23438, 26 Jul 2026.
- Anderson, A. *The AI Codebase Maturity Model.* arXiv:2604.09388, 10 Apr 2026.
- Shahid, A., Suttie, G. & Black, P. *Collaborative Human-Agent Protocol (CHAP).* arXiv:2606.09751, 8 Jun 2026.
- Ou, C. *Progressive Autonomy as Preference Learning.* arXiv:2605.19151, 18 May 2026.
- Luo, A. & Ding, J. *Nonuniformity Principle in Human-AI Coworking.* arXiv:2607.16530, 17 Jul 2026.
- Dhanorkar, S., Passi, S. & Vorvoreanu, M. *Human oversight of agentic systems in practice.* arXiv:2606.05391, 3 Jun 2026.
- Armesto, M. & Kolb, C. *Orchestrating Human-AI Software Delivery.* arXiv:2603.20028, 20 Mar 2026.
- Hu, H. et al. *Why Human Guidance Matters in Collaborative Vibe Coding.* arXiv:2602.10473, 11 Feb 2026 (v2 6 Mar 2026).
- Yu, H. et al. *Habituation at the Gate.* arXiv:2606.22721, 21 Jun 2026.
- Guo, D., Wu, J. & Yiu, S.-M. *When Can Human-AI Teams Outperform Individuals?* arXiv:2605.08710, 9 May 2026.
- Guo, D., Cao, C., Yuan, F. et al. *Self-Authored Verification Is Unreliable in Heuristic Self-Improving Agents.* arXiv:2607.24300, 27 Jul 2026.
- Wang, S., Qian, P., Lin, Y. et al. *Phantom Guardrails.* arXiv:2607.13083, 13 Jul 2026.
- Lee, H., Xu, J., Seely, J., Lee, D. & Zaharia, M. *Recursive Harness Self-Improvement.* arXiv:2607.15524, 17 Jul 2026.
- Wang, X. J. et al. *Knowledge-Centric Self-Improvement.* arXiv:2607.19592, 21 Jul 2026.
- Dhakal, A., Neupane, K. & Chaudhary, A. *Baselines Before Architecture.* arXiv:2607.13085, 13 Jul 2026.
- Soni, D. *Falsifiable Release Gates for Self-Improving Systems.* arXiv:2607.13070, 11 Jul 2026.
- Cohen, R., Feng, L., Bloch, A. & Kraus, S. *The Persuasion Paradox.* arXiv:2604.03237, 31 Jan 2026.
- Storey, M.-A. *From Technical Debt to Cognitive and Intent Debt.* arXiv:2603.22106, 23 Mar 2026.
- Yao, B. et al. *From Human-Human Collaboration to Human-Agent Collaboration.* arXiv:2602.05987, 5 Feb 2026.
- Guan, Z. & Rieh, S. Y. *Envisioning Sensemaking in Multi-Human, Multi-Agent Collaborative Knowledge Work.* arXiv:2606.09840, 23 Apr 2026.
- Kotalwar, N., Das, R. & Rose, C. *Searching for Synergy in Shared Workspace Human-AI Collaboration.* arXiv:2606.18413, 16 Jun 2026.
- Kowalyshyn, K. & Scheutz, M. *Are you with me?* arXiv:2605.03149, 4 May 2026.
- Samadi, M. A. et al. *TRAIL.* arXiv:2607.12180, 13 Jul 2026.
- Samu, M. S. S. et al. *AI as Teammate or Tool?* arXiv:2602.15865, 26 Jan 2026.
- Zhu, C., Wang, X. & Zhang, W. *pAI-Econ-claude.* arXiv:2607.21268, 23 Jul 2026.
- Caraeni, A., Shick, A. & Lan, A. *Cognitive Offloading in Agile Teams.* arXiv:2604.13814, 15 Apr 2026.
- Webb, N. & Hunt, E. R. *Active Trust Management for Successful Human-Robot Teaming.* arXiv:2607.13595, 15 Jul 2026.
- Tang, Y. & Runkler, T. *LLM-Based Agentic Systems for Software Engineering.* arXiv:2601.09822, 14 Jan 2026.
- De La Cruz, E. *From Code-Centric to Intent-Centric Software Engineering.* arXiv:2605.11027, 10 May 2026.

**2023–2025 — recent but dated**

- Crowley, J. L. et al. *A Hierarchical Framework for Collaborative Artificial Intelligence.* IEEE Pervasive Computing 22(1):9–18, 2023. doi:10.1109/MPRV.2022.3208321. Preprint arXiv:2212.08659.
- Feng, K. J. K., McDonald, D. W. & Zhang, A. X. *Levels of Autonomy for AI Agents.* arXiv:2506.12469, 2025. Knight First Amendment Institute.
- Wang, M. et al. *Adaptive Human-Agent Teaming: A Review from the Process Dynamics Perspective.* arXiv:2504.10918, 2025.
- Zou, H. P. et al. *A Call for Collaborative Intelligence.* arXiv:2506.09420, 2025.
- Kwa, T. et al. *Measuring AI Ability to Complete Long Software Tasks.* arXiv:2503.14499, 2025 (v4).
- Vaccaro, M., Almaatouq, A. & Malone, T. *When combinations of humans and AI are useful.* Nature Human Behaviour, 2024. doi:10.1038/s41562-024-02024-1.
- O'Neill, T. A., Flathmann, C., McNeese, N. J. & Salas, E. *Human-autonomy teaming: Need for a guiding team-based framework?* Computers in Human Behavior, 2023. doi:10.1016/j.chb.2023.107762.
- Berretta, S. et al. *Defining human-AI teaming the human-centered way.* Frontiers in AI 6:1250725, 2023. doi:10.3389/frai.2023.1250725.

**Foundational — history of the field, not live constraints**

- Thibaut, J. W. & Kelley, H. H. *The Social Psychology of Groups.* Wiley, 1959.
- Thompson, J. D. *Organizations in Action.* McGraw-Hill, 1967.
- Van de Ven, A. H., Delbecq, A. L. & Koenig, R. *Determinants of Coordination Modes within Organizations.* American Sociological Review 41(2):322–338, 1976. doi:10.2307/2094477.
- Sheridan, T. B. & Verplank, W. L. *Human and Computer Control of Undersea Teleoperators.* MIT MMSL / ONR, 1978. doi:10.21236/ada057655.
- Bainbridge, L. *Ironies of Automation.* Automatica 19(6):775–779, 1983. doi:10.1016/0005-1098(83)90046-8.
- Hollnagel, E. & Woods, D. D. *Cognitive Systems Engineering: New wine in new bottles.* IJMMS 18(6):583–600, 1983. doi:10.1016/S0020-7373(83)80034-0.
- Endsley, M. R. *Toward a Theory of Situation Awareness in Dynamic Systems.* Human Factors 37(1):32–64, 1995. doi:10.1518/001872095779049543.
- Endsley, M. R. & Kiris, E. O. *The Out-of-the-Loop Performance Problem and Level of Control in Automation.* Human Factors 37(2):381–394, 1995. doi:10.1518/001872095779064555.
- Salas, E., Prince, C., Baker, D. P. & Shrestha, L. *Situation Awareness in Team Performance.* Human Factors 37(1):123–136, 1995. doi:10.1518/001872095779049525.
- Parasuraman, R., Sheridan, T. B. & Wickens, C. D. *A model for types and levels of human interaction with automation.* IEEE T-SMC-A 30(3):286–297, 2000. doi:10.1109/3468.844354.
- Marks, M. A., Mathieu, J. E. & Zaccaro, S. J. *A Temporally Based Framework and Taxonomy of Team Processes.* AMR 26(3):356–376, 2001. doi:10.2307/259182.
- Klein, G., Woods, D. D., Bradshaw, J. M., Hoffman, R. R. & Feltovich, P. J. *Ten Challenges for Making Automation a "Team Player".* IEEE Intelligent Systems 19(6):91–95, 2004. doi:10.1109/MIS.2004.74.
- Hollnagel, E. & Woods, D. D. *Joint Cognitive Systems: Foundations.* CRC Press, 2005. doi:10.1201/9781420038194. Woods & Hollnagel, *Patterns*, 2006. doi:10.1201/9781420005684.
- Salas, E., Sims, D. E. & Burke, C. S. *Is there a "Big Five" in Teamwork?* Small Group Research 36(5):555–599, 2005. doi:10.1177/1046496405277134.
- Parasuraman, R. & Manzey, D. H. *Complacency and Bias in Human Use of Automation.* Human Factors 52(3):381–410, 2010. doi:10.1177/0018720810376055.
- Johnson, M. et al. *The Fundamental Principle of Coactive Design: Interdependence Must Shape Autonomy.* LNCS, 2011. doi:10.1007/978-3-642-21268-0_10. And *Coactive Design*, JHRI 3(1):43–69, 2014. doi:10.5898/JHRI.3.1.Johnson.
- Wildman, J. L. et al. *Task Types and Team-Level Attributes.* Human Resource Development Review 11(1):97–129, 2012 (online 2011). doi:10.1177/1534484311417561.
- Onnasch, L., Wickens, C. D., Li, H. & Manzey, D. *Human Performance Consequences of Stages and Levels of Automation.* Human Factors 56(3):476–488, 2014. doi:10.1177/0018720813501549.
- Endsley, M. R. *From Here to Autonomy.* Human Factors 59(1):5–27, 2017. doi:10.1177/0018720816681350.
- Wynne, K. T. & Lyons, J. B. *An integrative model of autonomous agent teammate-likeness.* Theoretical Issues in Ergonomics Science, 2018. doi:10.1080/1463922X.2016.1260181.
- Demir, M., Cooke, N. J. & Amazeen, P. G. *A conceptual model of team dynamical behaviors and performance in human-autonomy teaming.* Cognitive Systems Research, 2018. doi:10.1016/j.cogsys.2018.07.029.
- Shneiderman, B. *Human-Centered Artificial Intelligence: Reliable, Safe & Trustworthy.* IJHCI 36(6):495–504, 2020. doi:10.1080/10447318.2020.1741118. And *Human-Centered AI*, OUP 2022, ch. "Two-Dimensional HCAI Framework", doi:10.1093/oso/9780192845290.003.0008.
- O'Neill, T., McNeese, N., Barron, A. & Schelble, B. *Human–Autonomy Teaming: A Review and Analysis of the Empirical Literature.* Human Factors, 2020. doi:10.1177/0018720820960865.
