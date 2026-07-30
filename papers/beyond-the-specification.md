# Beyond the Specification

## An Academic Critique of Specification-Driven Development for Frontier Agent Teams

**Status:** `WORKING DRAFT` — revision 3, defect-injection thesis
**Draft date:** 2026-07-30
**Review status:** Not peer reviewed; conceptual and evidence review in progress
**Supersedes:**
— *Revision 1* attacked the **form** of the specification (its prior completeness, its status as primary controller) and replaced it with a continuously revised but still human-authored intent. That successor preserved the human as the source and therefore preserved the bottleneck the paper had just diagnosed, running at a faster clock.
— *Revision 2* corrected the source question and argued that the human is the wrong **source** of the specification because research is a better one, treating human authorship as merely inefficient.
— *Revision 3* completes it. The human-authored specification is not merely a bottleneck. **It is a defect injection point.** It imports one person's subjectivity at the moment of highest leverage in the system, and every downstream artifact inherits it. Prior positions are recorded rather than deleted; this repository is a research record.
**Evidence map:** [`../research/claim-source-map-beyond-specification.md`](../research/claim-source-map-beyond-specification.md)
**Adversarial review:** [`../research/adversarial-review-notes.md`](../research/adversarial-review-notes.md)
**Capability scan:** [`../research/2026-07-30-mining-and-capability-scan.md`](../research/2026-07-30-mining-and-capability-scan.md) — **landed 2026-07-30** and cited in §7. It confirms that no prior art exists for the paper's central mechanism and reports current evidence that runs in both directions; §7.7 states the adverse part first.

## Abstract

This working paper critiques specification-driven development and then draws the conclusion its earlier revisions stopped short of. The classical critique establishes two things from the requirements-engineering literature: that decision-relevant knowledge frequently does not exist before execution, and that maintaining a governing specification consumes scarce human bandwidth. Both premises indict the human, not the document. If the knowledge does not exist ex ante then no amount of elicitation retrieves it, because there is nothing in the informant's head to retrieve; and if the human is the bandwidth constraint then routing intent through the human throttles delivery at its highest-leverage point. The conclusion is that **the human is not the right source of the specification — research is.** The paper then presses further. Under the operating claim that current frontier models are at general-intelligence level for software delivery work, human authorship is not neutral-but-slow: it is **actively harmful**, because the specification is the point of maximum leverage in the system and human-authored intent injects subjectivity, recency, fatigue and politics there, where every downstream option, architecture and acceptance criterion inherits it. The same analysis extends from authorship to intervention: human-in-the-loop and human-on-the-loop are net-negative for SDLC work, through six separable mechanisms — quality import, plan destruction, signal corruption, latency without quality, bottleneck, and complacency-driven reviewer degradation — of which only signal corruption compounds across runs. In-the-loop and on-the-loop failures are distinguished because their remedies are opposite. Specifications survive in full force as machine-checkable boundaries, formal models and regulated artifacts; what does not survive is the human as their author or their reviewer. What does survive is human **ratification** — a legitimacy operation, not an epistemic one — and the paper argues that conflating ratification with review is the route by which a refuted quality claim re-enters a design. A dated-measurement rule excludes pre-2026 findings on model limitations as live constraints while admitting human-factors findings of any age, and the paper justifies that asymmetry from the rule's own premises. A provisional-rejection agenda specifies the discriminating experiment and names the result that would refute the thesis.

## 1. Three questions, and the two this paper was avoiding

A specification may be prose, a contract, an invariant, a model, a test, an interface description, a safety constraint, or an acceptance condition. Criticising all of these together would be incoherent, and revision 1 was right to refuse.

But revision 1 conflated questions that come apart cleanly, and revision 2 separated only two of the three:

> **The form question.** What shape should the governing artifact take? Frozen prose, or continuously revised layers? Complete before execution, or elaborated during it?

> **The source question.** Who or what should *author* it — a human informant, or a research process?

> **The sign question.** Given an answer to the source question, is human authorship merely *worse than* the alternative, or is it *negative* — does inserting it degrade an output that would otherwise have been better?

Revision 1 answered only the form question, then proposed "living intent controlled by legitimate authorities": a human-authored artifact with a faster revision cycle, which is the same dependency at a higher clock rate. Revision 2 answered the source question and assumed the sign was merely unfavourable — human authorship as a lossy channel to be routed around. Revision 3 answers the sign question: it is negative, and §7.5 gives the mechanism.

The target is therefore stated at three levels.

> **Strong complete-spec doctrine** (form target, retained): humans can and should create a sufficiently complete governing representation before execution, and it should remain the primary controller. This remains an **analytic limiting case**; no source corpus has been assembled showing a representative school endorsing it, and "sufficiently complete" and "primary controller" still lack operational definitions.

> **Human-source doctrine** (source target): whatever its form or cadence, the governing representation should originate in human statement of intent, obtained by elicitation. This is not a limiting case. It is the near-universal default of requirements practice, of specification-driven agent workflows, and of revision 1 of this paper.

> **Human-review doctrine** (sign target, new): whatever its source, the governing representation and the work derived from it should pass through human inspection, because inspection catches errors. This is the quality claim, and §7.5–§7.6 argue it is false and harmful.

> `FRONTIER PROPOSITION` The successor is neither specification-free development nor faster human authorship. It is layered, traceable governance in which the intent layer is **derived by research and mining** rather than elicited, the machine-checkable layers are retained in full force, and the human position is **ratification without inspection** rather than review.

No verified primary source directly compares elicited against derived intent in persistent, repository-scale agent teams, and none compares intervened against unintervened agent-led delivery on current systems. The paper's central agent-era claims are not `EVIDENCE`; §15 specifies what would make them so.

## 2. Research questions

1. Which practices are grouped under specification-driven development, and which one is criticised?
2. What decision-relevant knowledge can be represented before execution, and what emerges through investigation?
3. If decision-relevant knowledge does not exist ex ante, from what source can it be obtained — and is elicitation from a human informant one of them?
4. Does derived intent match revealed stakeholder preference better or worse than elicited intent?
5. **Is human authorship of the specification neutral-but-slow, or does it inject defects that propagate to every downstream artifact?**
6. **Does human review of agent-led work improve or degrade output quality, wall-clock time, and downstream defect rate — and do in-the-loop and on-the-loop review fail differently?**
7. Does human specification maintenance become a bottleneck as agent execution and parallelism increase, and does the bottleneck bind harder over time?
8. When is divergence harmful drift and when is it justified learning, once intent revision is no longer a human act by default?
9. Which forms — contracts, invariants, policies, interfaces, tests, safety constraints, regulated artifacts — remain indispensable, and does any of them require a human *author* or *inspector* as opposed to a human *ratifier*?
10. Where does human-source or human-review specification remain superior, and for which of the three durable reasons?

## 3. Taxonomy

Retained from earlier revisions, with additions marked.

**Spec-first.** A substantial specification precedes implementation.

**Spec-anchored.** A specification remains a principal coordination artifact but evolves with implementation.

**Specification-as-source.** Downstream artifacts are generated from or subordinate to the specification. Note the terminological collision: "as-source" here means *source of derivation for downstream artifacts*, a form property, orthogonal to the source question in this paper's sense.

**Formal specification.** A mathematically precise model used to state or reason about selected behaviour or properties.

**Executable constraint.** A machine-checkable contract, invariant, test, policy, or acceptance condition.

**Completeness.** Not document length. Candidate dimensions: behavioural, interface, exception, decision and traceability coverage. The form-thesis is untestable until completeness has an operational measure.

**Discovery.** Decision-relevant information generated through prototyping, execution, testing, environmental inspection, or operation.

**Drift.** A changed relationship among intent, blueprint, implementation and evidence. Not inherently illegitimate.

*(rev. 2)* **Elicited intent.** Intent obtained by asking a human informant what they want, need, prohibit, or will accept. Interviews, workshops, user stories, acceptance-criteria sessions and the "grill me until you understand the requirement" ritual are all elicitation.

*(rev. 2)* **Derived intent.** Intent produced by research and mining over corpora and signals: domain literature, comparable and competing products, failure-mode and incident records, regulatory and standards patterns, prior outcomes on this codebase, and accept/reject/edit history. Each entry carries the derivation that produced it.

*(rev. 2)* **Seed.** A one-line statement of the idea. Distinguished from a specification: a seed is an entry point for research, not a container of requirements.

*(rev. 2)* **Ratification.** A human act of accepting or overriding, distinguished from authoring. Ratification is a legitimacy operation; authorship is an epistemic one. Regulated regimes frequently require the first and rarely require the second — a distinction §12 argues has been systematically missed.

*(new)* **Leverage.** The number of downstream decisions an artifact conditions. The intent layer has the highest leverage in the system: every option, architecture, acceptance criterion and test inherits from it. Leverage is why the sign question matters more at the specification than anywhere else — an error in a module is local; an error in intent is systemic.

*(new)* **Defect injection point.** A position in the pipeline at which an error enters and propagates rather than being caught. §7.5 argues human-authored intent is one.

*(new)* **HITL / HOTL.** Human-in-the-loop: a human occupies a position *inside* the execution path and progress depends on their act. Human-on-the-loop: a human monitors from outside and may intervene, but progress does not depend on them. They fail differently and their remedies are opposite (§7.6).

## 4. The strongest case for specification — and what it is a case *for*

The strongest defender does not insist on a frozen prose document. They argue that explicit artifacts externalise intent, constrain unreliable generation, stabilise interfaces, preserve institutional memory, enable audit and testing, make disagreement visible, and support formal reasoning.

> `EVIDENCE` Requirements engineering has long been described as interleaved, iterative, human-centred and evolutionary rather than a one-time capture phase ([Nuseibeh and Easterbrook](https://doi.org/10.1145/336512.336523)).

> `EVIDENCE` Parnas and Clements argue both that real projects cannot follow a perfectly rational derivation from complete requirements, and that reconstructing disciplined artifacts supports review, testing, transfer and maintenance ([Parnas and Clements](https://doi.org/10.1109/TSE.1986.6312940)).

> `EVIDENCE` Design by Contract makes preconditions, postconditions and invariants explicit at module boundaries ([Meyer](https://doi.org/10.1109/2.161279)).

> `EVIDENCE` The seL4 work established machine-checked refinement from an abstract specification to an 8,700-line C microkernel under stated assumptions and exclusions ([Klein et al.](https://doi.org/10.1145/1629575.1629596)).

> `EVIDENCE` AWS engineers reported that TLA+ model checking exposed subtle design defects in internally described distributed systems, although the report was first-party and did not model complete products ([Newcombe et al.](https://doi.org/10.1145/2699417)).

These defeat any categorical anti-specification thesis, and none is advanced here. Specifications are especially defensible where properties are stable and formalisable, consequences severe, interfaces cross organisations, implementation irreversible, runtime experimentation unsafe, or assurance obligations demand explicit evidence.

**But observe what these establish and what they do not.** Every one is an argument about *form*: that precision helps, that machine-checkable boundaries catch errors, that explicit artifacts survive personnel turnover, that refinement proofs establish properties under assumptions. **None argues that the artifact must be authored or inspected by a human.** seL4's abstract specification is load-bearing because it is precise and machine-checked, not because a person typed it. Design by Contract's invariants constrain a boundary regardless of what produced them. TLA+ found defects because the model was checkable — by a checker.

> `INFERENCE` The established case for specification is silent on the source and sign questions. Its evidence transfers wholly to a derived specification of equal precision, and the burden falls on whoever asserts that human authorship or human inspection contributes something the form does not. To this paper's knowledge that argument has not been made explicitly in the literature, because the human source was never a contested variable and therefore never had to be defended.

That is the opening. **The human-source and human-review doctrines are not defended in the literature; they are assumed.** Assumptions never contested are rarely load-bearing on evidence.

## 5. Relevant knowledge may not exist ex ante

> `EVIDENCE` Commissioners may be unable to state everything they know or want; implementation reveals relevant facts; environments change; designers must backtrack ([Parnas and Clements](https://doi.org/10.1109/TSE.1986.6312940)).

> `EVIDENCE` Stakeholder goals can be tacit, distributed, conflicting, and changed by the introduction of the system itself ([Nuseibeh and Easterbrook](https://doi.org/10.1145/336512.336523)).

> `EVIDENCE` In a survey spanning 228 companies in ten countries, respondents frequently reported incomplete or hidden requirements, communication flaws, moving targets and underspecification among practical requirements problems ([Méndez Fernández et al.](https://doi.org/10.1007/s10664-016-9451-7)).

Revision 1 read these as an argument against *prior completeness*. That reading is too weak.

Read the finding precisely. It is not that stakeholders know what they want and express it badly — that would be a bandwidth problem with an interviewing solution. The finding is stronger: goals are **tacit** (unavailable to the informant for report), **distributed** (no single informant holds them), **conflicting** (no consistent object exists to be reported), and **changed by the system itself** (the object does not exist at the time of asking).

> `INFERENCE` Against a target with those four properties, elicitation is not merely lossy — it queries a source that does not contain the answer. Better interviewing cannot recover what the informant does not hold, and a faster revision cycle cannot either. What the literature has documented for twenty-five years as a *limit of the requirements process* is more precisely a limit of the **informant as an oracle**.

And here the sign question begins to bite. An informant asked for something they do not hold does not return nothing. **They return something.** They confabulate from what they saw last, what a competitor shipped, what a stakeholder complained about on Tuesday, what they can defend in the meeting. That output is then written down, given the authority of a requirement, and inherited by everything downstream. This is not a lossy channel. It is a **generative** one, and what it generates is unlabelled.

> `INFORMED HYPOTHESIS` Requiring apparent completeness before bounded investigation forces premature decisions, hides uncertainty, and makes early ignorance authoritative. Requiring *human authorship* of intent does the same thing more durably, because it makes one informant's confabulation authoritative at every revision rather than only at the first.

The standing objection is avoidable negligence: good requirements work might have found the missing constraint. It survives, because it distinguishes genuinely emergent information from foreseeable omission and from implementation mistake. But note where it points. If diligent *research* would have found the constraint, then research is the operation that produces intent, and the informant was a proxy for it — slow, partial, unrepeatable. The objection concedes the conclusion while appearing to resist it.

## 6. Completeness can relocate ambiguity

More prose can surface ambiguity; it can also encode multiple plausible interpretations without resolving them. A document may be complete in sections and still fail semantically.

> `INFORMED HYPOTHESIS` Beyond a task-dependent threshold, additions to a prose specification exhibit diminishing returns unless they improve independently measured semantic agreement, behavioural coverage, or decision traceability.

The dependent variables are not pages or tokens but disagreement, rework, escaped defects, exception coverage and outcome quality. This weakens if increasing verified completeness consistently improves outcomes without disproportionate delay.

Derived intent has a property elicited intent lacks: **each entry carries its derivation**, so ambiguity is traceable to the corpus and the inference that produced it, and a contested entry can be argued with rather than merely overridden. Elicited intent's ambiguity is frequently invisible even to its author, because the informant cannot report the interpretation they did not know they were making. Whether recorded-and-contestable ambiguity outperforms invisible ambiguity is open (§15, D2), not a settled advantage.

## 7. From bottleneck to defect injection

### 7.1 The mechanism claims, as dated history

> `DATED HISTORY` Bounded coding agents of the 2023–2024 generation demonstrated action revision through interface and execution feedback ([SWE-agent](https://arxiv.org/abs/2405.15793)); Reflexion demonstrated across-attempt textual memory on bounded tasks ([Shinn et al.](https://proceedings.neurips.cc/paper_files/paper/2023/file/1b44b878bb782e6954cd888628510e90-Paper-Conference.pdf)); AgentCoder, an unreviewed preprint evaluated on HumanEval and MBPP snippets, separated generated programmer, test-designer and test-executor roles, though its generated tests are not independent assurance ([Huang et al.](https://arxiv.org/abs/2312.13010)).

Cited as history: they showed the *mechanisms* exist. Revision 1 additionally used them as a ceiling and treated that ceiling as a live constraint on current systems. Under the dated-measurement rule that use is withdrawn. A 2023 evaluation of a 2023 scaffold bounds a 2023 system.

### 7.2 The rule, and its consistent application

> `RULE` Claims about what current systems cannot do require dated measurements of current systems. Pre-2026 findings on model limitations — hallucination, reasoning failure, code-quality deficit, taste deficit, "AI slop" — are admissible as history and inadmissible as live constraints. Where no current measurement exists, write **`UNMEASURED ON CURRENT MODELS`** and specify the measurement.

The rule cuts both ways or it is worthless. This paper claims no support from any favourable pre-2026 agent result either.

It also has an asymmetric consequence that must be stated rather than exploited quietly. The rule's justification is that **the model term moves and the human term does not**. It follows that findings about *human* limitations — vigilance decrement, complacency, bandwidth, bias — do not decay comparably and remain admissible at any age. That is not convenient special pleading; it is the rule applied to its own premise, and it admits evidence that constrains this paper's architecture as well as evidence that helps it (§7.6, M6; §13).

Applied to this literature the rule bites hard, and the recency audit is itself a finding ([scan §2.0](../research/2026-07-30-mining-and-capability-scan.md)). The canonical citation for "humans win on long-horizon work" is RE-Bench (2024-11-22, 61 human experts, 71 eight-hour attempts) — **20 months old, on Claude 3.5 Sonnet and o1-preview, predating agentic harnesses entirely**. PaperBench (April 2025) is 15 months old. The most-cited number in the developer-productivity debate — a 19% slowdown — describes February-to-June 2025 tooling and **was superseded by its own authors in February 2026**, whose follow-up found an 18% speedup for the same cohort with confidence intervals crossing zero and which they characterise as *"very weak evidence."* The point is not that the newer number is right. It is that the older one is not about anything that currently exists.

The reverse discipline costs this paper something and is recorded in §7.7.

### 7.3 The asymmetry that makes the bottleneck argument stronger with time

A human-versus-model comparison has two terms. **The human term is stable.** Specification-writing throughput, working memory, availability, consistency across sessions, resistance to recency and political bias — none has measurably improved since the requirements literature of §5 was written, and there is no mechanism by which it would. **The model term is not stable.**

> `INFERENCE` Any *stale* measurement of the ratio between agent throughput and human specification throughput can only **understate** the current ratio. This is the rare case where the dated-measurement rule is not merely a refusal to conclude but licenses a directional inference: old evidence here is conservative, not neutral. The bottleneck argument does not need a 2026 measurement to know which way it moved — only to know by how much.

> `INFORMED HYPOTHESIS` If persistent agent teams investigate and execute technical alternatives faster than humans can maintain a governing representation, requiring humans to pre-decide technical questions reduces throughput without increasing legitimate control, and the gap widens monotonically.

Costed honestly this must include specification, review, correction and incident costs. It fails if spec-centric teams scale with stable human effort *and* superior risk-adjusted outcomes.

### 7.4 The conclusion revision 1 stopped short of

Two premises, both from the requirements literature rather than from any claim about AI:

**P1 (§5).** Decision-relevant knowledge frequently does not exist ex ante in the human informant. Goals are tacit, distributed, conflicting, and altered by the system's own introduction.

**P2 (§7.3).** Human specification bandwidth is the binding constraint on agent-led delivery, and it is the term that does not improve.

Revision 1 held both and concluded the specification should be *continuously revised*. That does not follow. If the knowledge is not in the informant, revising more often asks the same empty source repeatedly. If the human is the constraint, revising more often *increases the load on the constraint*. Revision 1's successor made both premises worse and presented it as a fix.

> **The human is not the right source of the specification. Research is.**

Intent — goals, constraints, prohibitions, non-functional posture, audience typing, taste commitments, acceptance criteria — should be **derived** by domain and problem research across the whole lifecycle and by mining over comparable products, failure-mode and incident corpora, regulatory and standards patterns, prior outcomes on this codebase, and accept/reject/edit history; and continuously revised against runtime evidence. The human contributes a seed and ratification where legitimacy requires it — not authorship.

Three immediate consequences.

**Elicitation is not merely inefficient; against a tacit and distributed target it is invalid.** The interview measures what the informant can currently articulate, which §5's own sources say is not the thing of interest.

**Acceptance criteria become an output, not an input**, derived per option from research into what the category, the failure record and the regulatory pattern require. This is the most concrete deletion from conventional practice and it is directly testable (§15, D3).

**The "grill me" ritual inverts.** The model does not interrogate the human to extract the specification. It self-grills through research, mining and multi-agent critique, then discloses 3–5 sharply differentiated packages — functional scope, non-functional posture, target audiences, full-stack sketch, cost/risk/time/complexity trade-offs, residual uncertainties, acceptance criteria — plus an explicit escape route, with one already selected and executing.

### 7.5 The specification as a defect injection point

Revision 2 stopped here, with the human as a *worse source*. The sign question was left at zero: route around the human because research is better, not because the human is harmful. That is still too soft, and the reason is **leverage**.

The intent layer conditions every downstream decision. An error in a module is local and is caught by a test. An error in intent is systemic: it is inherited by every option generated, every architecture derived, every acceptance criterion written, and every test built to satisfy those criteria. **A wrong requirement is not caught by conformance checking — it is confirmed by it**, because the system verifies against the thing that is wrong. This is §8's point restated at the point of maximum consequence.

Now combine with §5. An informant asked for what they do not hold produces something anyway, and what they produce carries recency, fatigue, availability bias, organisational politics and whatever they saw last. That output is unlabelled: it does not arrive marked as confabulation, and neither the informant nor the analyst can tell which parts are which.

> `INFORMED HYPOTHESIS` Human authorship of the intent layer is therefore not a neutral-but-slow channel. It is a **defect injection point**: it introduces unlabelled, unattributed subjectivity at the position of highest leverage, where it is amplified by every downstream derivation and confirmed rather than caught by every downstream check. The expected sign of human authorship is **negative**, not merely suboptimal.

Three properties distinguish this from ordinary "requirements are hard" complaint.

**The defects are unlabelled.** A derived entry carries its derivation and can be contested at the corpus; an elicited entry carries only the informant's authority. There is no artifact to argue with.

**They are amplified rather than dampened.** Downstream process — decomposition, design, test generation, conformance checking — all propagate the intent faithfully. Faithful propagation of a defect is amplification.

**They are confirmed by verification.** The stronger the assurance stack, the more confidently a wrong requirement is delivered. High-rigour environments amplify intent defects *more*, which inverts the usual intuition that consequential domains need more human authorship.

> `MEASUREMENT OWED` The sign claim is unmeasured. **D4:** seeded-defect propagation — introduce a known-wrong intent entry into elicited and derived arms and measure how far it travels before detection, and by what. This is the cleanest available test of the amplification property and it does not require settling the harder preference question of D1.

### 7.6 The same analysis applied to review: HITL and HOTL are net-negative

Authorship and review are the same operation at different times: in both, a human decision is substituted for an agent decision inside a pipeline whose other stages are agent-quality. The companion paper, *Agent-First, Human-Second*, develops this at length; the mechanisms are stated here because they apply to the specification and its downstream artifacts specifically.

**M1 — Quality import.** A human decision substituted for an agent decision is, on the strong claim, a worse decision. Applied to specifications: the reviewer's objection to a derived constraint is the elicitation problem returning through a side door.

**M2 — Plan destruction.** Mid-flight intervention invalidates a plan researched and costed as an internally consistent whole. A small stated change can invalidate an architecture derived under a different constraint set. This holds *even if the correction is right*, which makes it the least contested mechanism in the set.

**M3 — Signal corruption.** Corrections mix genuine preference with fatigue, recency and politics. Because derived intent feeds on accept/reject/edit history, that unlabelled mixture becomes training signal for the intent layer. **This is the only mechanism that compounds**: M1 and M2 damage one run, M3 damages every subsequent one, and it does so invisibly, producing confident, well-derived, wrong intent. It is §7.5's defect injection arriving through the correction channel rather than the authorship channel — which means an architecture that removes the human as author but retains them as corrector has closed the front door and left the back one open.

**M4 — Latency without quality.** Review adds wall-clock delay; if it does not change the outcome it is pure cost. The design consequence is a burden-of-proof rule: the reviewer must show the review changed something. A review step with a near-zero change rate should be deleted, not celebrated.

**M5 — Bottleneck.** §7.3. Note this does not require the strong claim: even a human better at every decision caps the system at their own rate.

**M6 — Complacency and out-of-the-loop degradation.** A human kept nominally in the loop but practically idle is a worse reviewer than one who never was.

> `INFERENCE (human factors; non-decaying)` The classical automation literature identifies this directly: automating the routine leaves the human the tasks automation cannot do while removing the practice that made them competent at those tasks, and monitoring for rare failure is a task humans perform poorly ([Bainbridge, *Ironies of Automation*, Automatica 19(6), 1983](https://doi.org/10.1016/0005-1098(83)90046-8)); related work describes misplaced trust and monitoring failure in automated systems generally ([Parasuraman and Riley, *Human Factors* 39(2), 1997](https://doi.org/10.1518/001872097778543886)).
>
> **Admissibility note.** These are old sources in a 2026 argument and the dated-measurement rule is applied to them rather than waived. They are admissible **because they measure humans, not models** (§7.2). They are labelled `INFERENCE`, not `EVIDENCE`: none studied software agents or agent-authored specifications, and the Bainbridge and Parasuraman-and-Riley entries are **not yet in the repository's admissibility ledger; their verification is owed.**

**HITL and HOTL fail differently and their remedies are opposite.** In-the-loop blocks and injects: progress waits, and what arrives is a human-quality decision. On-the-loop intervenes late, when the plan has elaborated, unwinding costs most and the intervener's context is stalest — and it adds M6, because a monitor with nothing to do stops monitoring. The predicted ordering of total harm is **no loop < HITL < HOTL**. This matters because the standard reform is to move from the first to the second, which on this account trades a known cost for a worse and less visible one: HOTL *feels* cheap, since most of the time nothing happens, and its cost is concentrated in the rare intervention — exactly the distribution that average-based monitoring misses.

> `MEASUREMENT OWED` The ordering is unmeasured (§15, D5) and is one of the paper's cleaner falsifiers: if late intervention costs *less* than early intervention, the model of intervention cost proposed here is wrong.

### 7.7 What the current evidence says, adverse findings first

A paper that excludes stale adverse evidence owes the reader candour about fresh evidence. The 2026-07-30 capability scan supplies both directions and is reported here without selection.

**Against §7.6.**

> `EVIDENCE (2026-03-16)` *Human-AI Synergy in Agentic Code Review* (arXiv 2603.15911): **278,790 code-review conversations across 300 open-source GitHub projects.** Humans supplied feedback types AI did not — understanding, testing, knowledge transfer. **AI suggestions were adopted at significantly lower rates; over half of unadopted AI suggestions were incorrect or superseded by a better fix; when adopted, AI suggestions produced significantly larger increases in code complexity and size.** Human reviewers took 11.8% more rounds on AI-generated code. The authors conclude AI can scale defect *screening* while human oversight remains critical.

This is the largest and freshest measurement bearing on §7.6 and it points the other way. Its construct differs from the system argued for here — the corpus is 2025-to-early-2026 GitHub *review bots* commenting on diffs, with no research phase, no derived intent, no independent evaluator — and its adoption-gap finding is exposed to the provenance bias below, since adoption is a human acceptance decision made with full knowledge of authorship. **The complexity-inflation finding is not so exposed, and it is the sharpest specific defect in the scan.** BS9 commits the paper to abiding by a randomised replication.

> `EVIDENCE (2025-10-05)` **GDPval** (arXiv 2510.04374): 1,320 real-world tasks across 44 occupations, built from the work of professionals averaging 14 years' experience; a domain expert ranks two unlabelled deliverables, the model's and a human expert's. Blind, human-comparator, expert-graded — the best experimental design available. At launch, best model **47.6% win-or-tie**, meaning **human experts were preferred 52.4% of the time.**

The strong capability premise on which §7.4 and §7.5 depend was therefore **falsified on the best-designed instrument in existence, as of October 2025**. The contrary figure is vendor-published (83% win-or-tie, 2026-03/04) with no independent replication, and the independent verification effort dropped the human arm entirely, becoming a model-versus-model LLM-judged Elo ladder. The paper's position is that this makes the question *open on a fast-moving quantity*, not that the October result was wrong.

**For §7.4 and §7.5.**

> `EVIDENCE (2026-06-03)` **The human evaluator is a biased instrument, and the bias is largest under careful evaluation.** *Frontiers in Psychology* 10.3389/fpsyg.2026.1827956: three experiments, n=65/126/127, **all stimuli AI-generated with only the label manipulated**. Identical artifacts labelled "AI" scored M=4.87 against M=5.29 labelled human — **−0.424 on a 7-point scale for the label alone**. Under cognitive load the gap is −0.112; under controlled processing −0.452, roughly four times larger.

The moderation is the load-bearing part: the penalty is deliberative, not perceptual. **The more carefully a human evaluates AI-authored work, the more they discount it for reasons unrelated to the work.** Every non-blind review process is miscalibrated by a known amount in a known direction, and rejection rates in non-blind review cannot be read as defect rates. Note the boundary: GDPval's graders were blind, so the adverse result above stands undiscounted.

> `EVIDENCE (2026-04-28)` **Machine-designed harnesses beat human-designed harnesses** (arXiv 2604.25850): an evolved harness reached 77.0% pass@1 on Terminal-Bench 2 against human-designed Codex-CLI at 71.9%, with cross-model transfer of +5.1 to +10.1pp. A dated, blind, direct human-versus-machine comparison on an engineering artifact, won by the machine. Narrow in scope — it is about engineering the thing that engineers — but it is the best-evidenced instance of the capability premise anywhere in the scan.

That work also reports a finding that constrains this paper's own prescription: gains concentrated in tools, middleware and long-term memory, and **"factual harness structure transfers while prose-level strategy does not."** A research habit written into a prompt is the form of intervention the evidence says does not transfer. It must be a component — a phase with tools, an artifact it must emit, and a check that fails without it.

**And on the paper's central mechanism: no prior art exists.**

The scan finds that of the five mining classes, **skill mining and harness mining are built and measured, constraint mining is research-stage and warm-start only, taste mining is research-stage with production capability regressing, and judgment mining is unbuilt and was unnamed before this repository.** The registries the field points to — skills.sh, skillsmp, Claude Skills, Hermes skills — are almost entirely a *registry* layer: searchable libraries of installable capabilities, not loops that derive new artifacts from experience.

The pattern is diagnostic and this paper should not soften it: **the two classes that automated are exactly the two with deterministic verifiers.** Skill and harness mining have unit tests and benchmark scores to optimise against. Taste, judgment and constraint mining do not, because they require modelling a person or a domain — which is precisely what derived intent requires. **The paper's central architectural bet is that a verifier can be constructed for the second kind**, and the honest ordering is to build the measurement before the mechanism. D1, D3 and the cold-start constraint study in §15.2 are the specifications of those missing verifiers.

Existing constraint and requirements work does not test the claim: the non-functional-requirement extraction line (arXiv 2503.15248; ReqNet; persona-driven extraction) all **starts from supplied functional requirements**, which is warm-start, not derivation from a seed. PrefEval (Feb 2025) measures adherence to *stated* preferences — a different and much easier task than inferring unstated ones.

**The asymmetry of what is missing.** On architecture, design taste and judgment prediction the comparison has never been run at any capability level. Two 2026 architecture benchmarks exist — R2ABench (68 projects, PRD → PlantUML, **edge hallucination the dominant failure mode**, and the important line, *"structural fidelity does not guarantee requirement coverage or traceability"*) and SAKE (2,154 multiple-choice questions) — and **neither has a practising architect producing a competing artifact**. Design Arena and WebDev Arena run the largest taste-measurement infrastructure ever built and have **never had a human-designer arm**. Anyone asserting that humans have better design or architecture judgment in July 2026, and anyone asserting the reverse, is stating a preference rather than reporting a measurement.

That missing ground is not neutral, and this is the paper's most contestable inferential step: **the only measuring device available is known to read low for one side** (the label penalty above, largest under careful processing). So *"nobody has measured it, therefore keep the human as author"* is not the cautious position; it is an unsupported position that defaults to a biased instrument. This does not make the sign thesis true. It makes the default that human authorship is safer unearned.

## 8. Conformance is not adequacy

Formal verification establishes correspondence to a model and selected properties under assumptions. It does not establish that the model expresses every legitimate stakeholder goal or environmental fact. Conversely, observed runtime success samples visited conditions and cannot prove universal or rare-event properties.

> `INFORMED HYPOTHESIS` Formal conformance evidence and runtime observations answer partly different questions with different limitations. This synthesis requires a dedicated runtime-assurance source map before promotion to `EVIDENCE`.

> `INFORMED HYPOTHESIS` Conformance plus independent runtime assurance predicts acceptable outcomes better than document conformance alone for uncertain, evolving systems.

The source and sign questions sharpen this rather than dissolving it. A derived specification can be verified against exactly as rigorously as an elicited one — proof obligations do not care where the model came from. But §7.5's amplification property means the *adequacy* gap is where the human-authorship defect lives, and it is precisely the gap conformance cannot see. What changes between arms is which adequacy failure is more likely: elicited intent fails by confabulation and omission that no artifact records; derived intent fails by inheriting corpus bias that *is* recorded. Both are invisible to conformance checking. §13 treats the second as a real cost rather than arguing it away.

## 9. Drift requires classification

- **Unauthorised drift:** implementation violates an active constraint.
- **Epistemic revision:** evidence invalidates an assumption.
- **Intent revision:** goals or priorities change.
- **Environmental drift:** operating conditions change.
- **Representation drift:** artifacts disagree without a recorded decision.

The strong complete-spec doctrine risks treating all divergence as failure; the opposite error treats every adaptation as learning. A legitimate process distinguishes the five and preserves authorisation and rationale.

Revision 1 added: "Runtime observations may motivate an intent-change proposal. They do not themselves authorise normative change." That was doing two jobs and only one survives.

**Epistemic revision requires no human.** When evidence invalidates an assumption the correction is a research operation, and requiring authorisation inserts the bottleneck into the fastest-moving loop in the system. Derived intent revises itself against runtime evidence, recording the evidence and the derivation.

**Normative revision requires ratification, for a reason that is not about competence.** Where a change alters a contested value commitment — a distributional trade-off, an accessibility floor, a retention posture, a risk tolerance — a named institution ratifies it. Not because it would choose better, but because someone must be answerable for a value decision made on others' behalf, and answerability cannot be delegated to a system that cannot be sanctioned. This is the normative/developmental reason, and it is a legitimacy argument, not a quality argument. Conflating them is what produced revision 1's human-authored intent, and §13 identifies it as the main surviving route by which the refuted quality claim returns.

**Ratification is not inspection.** A ratifier accepts a stated change on stated grounds; they do not re-derive it. The practical requirement is that derived intent **flags its normative entries**, so that the small ratification surface separates from the large epistemic one. If flagging fails, everything falls into the ratification path, ratification becomes review, and the bottleneck returns with all six mechanisms attached.

## 10. Scaling across heterogeneous agent teams

Specifications can provide a shared coordination surface, stable boundaries, reproducibility and inspectable intent. They can also produce divergent interpretations, stale local context, branch conflicts, duplicated investigation and unclear authority when treated as one oversized controller.

> `INFORMED HYPOTHESIS` A layered artifact system coordinates heterogeneous agents better than one comprehensive prose specification when each layer has explicit semantics, versioning, authority and reconciliation rules.

Fails if the layered system becomes equally expensive, easier to manipulate, or more internally inconsistent.

One place where the human-source doctrine had a real argument, stated fairly rather than skipped: a human-authored specification is a **shared referent**. Every agent reads the same sentence, and disagreement surfaces as disagreement about the text. Derived intent, if each agent derives its own, has no shared referent and fragments. The architecture must therefore make derivation a *shared* artifact with one authoritative version, not a per-agent activity. This is a genuine constraint and it is why derived intent must be an object in the system rather than a habit of each agent.

## 11. Proposed layered alternative

1. **Derived living intent** — mined and researched, each entry carrying derivation and evidence, normative entries flagged, human input entering as a weighted signal and as ratification, never as the root.
2. **Executable boundaries** where precision is possible: contracts, invariants, tests, policies, interfaces, hazards. *Undiminished by this paper and more important under it, since they carry assurance load the human reviewer was nominally carrying.*
3. **Living technical blueprint** recording architecture, assumptions, decisions and uncertainty.
4. **Constrained action** through least privilege, sandboxes, staged change and explicit escalation — escalating on legitimacy boundaries, never on uncertainty alone.
5. **Runtime assurance** from independent evaluation and operation; independence engineered and measured, not assumed from agent count.
6. **Traceable reconciliation** among intent, blueprint, implementation and evidence.
7. **Uncertainty registers** preserving unresolved questions instead of laundering them into confident prose.
8. **Versioned authority and evidence histories** for accountability and recovery.

> `FRONTIER PROPOSITION` This layered model, with a derived rather than elicited intent layer and ratification rather than review at the human boundary, should replace human-authored governing representations as the default primary controller for uncertain, reversible and observable agent work.

Deleting the reviewer does not delete the need for assurance; it deletes the pretence that a person reading a document was providing it. Layer 2 and layer 5 must actually do what review was nominally doing, and a team that removes the reviewer without building them has not implemented this paper.

The proposal can become bureaucratic, drift-prone, or vulnerable to agent manipulation — and derivation adds a manipulation surface elicitation lacked, since a corpus can be poisoned in ways an informant's memory cannot. It is not established consensus.

## 12. Retention rule — and what it retains

Up-front rigour should increase with:

- consequence and irreversibility;
- stable, formalisable hazards;
- distance between authority holder and executor;
- multi-party, supplier, procurement or regulatory boundaries;
- compositional proof obligations;
- weak independent runtime evaluation;
- inability to contain or roll back failure.

Adaptive execution is more defensible when:

- goals and actions are cheaply reversible;
- privileges are scoped and environments isolated;
- uncertainty is surfaced;
- evaluators are independent from implementers;
- changes and evidence remain traceable;
- normative conflict and consequential change trigger explicit ratification.

**Every item in both lists is about form, consequence and reversibility. Not one is about source or about inspection.** The conditions under which you want a precise, complete, machine-checked, formally verified artifact are orthogonal to who wrote it and to whether a person read it. A high-consequence domain demands *more* specification rigour and says nothing about whether a human should author or inspect it — and §7.5's amplification property suggests the opposite of the usual intuition, since a stronger assurance stack delivers a wrong requirement more confidently.

The regulated case is where human authorship is most often assumed and least often argued. FAA AC 20-115D recognises DO-178C and related supplements as an acceptable but not exclusive means of compliance ([FAA](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-115D.pdf)) — a point about applicability and recognition, not universal binding force. Regulatory regimes generally require that artifacts *exist*, meet stated properties, be traceable, and that a named party be **accountable**. That is ratification, not authorship, and not inspection.

> `MEASUREMENT OWED` Whether any specific regime — DO-178C, IEC 62304, ISO 26262, or an EU AI Act high-risk classification — imposes an explicit *human authorship* or *human inspection* obligation as distinct from a human accountability obligation is **not established in this repository**, and the admissibility ledger flags several as requiring licensed text inspection at clause level. This paper does not assert that derived intent satisfies any regulatory obligation. The clause-level review is owed, and until it is done the regulated case is a boundary where the paper declines to push.

## 13. Counterarguments

These argue against the *current* thesis. Earlier revisions' counterarguments are superseded.

**The critique attacks a waterfall caricature.** It would, if it targeted requirements engineering generally or the form question alone. The primary targets are source and sign, and on those the charge does not land: iterative, spec-anchored and living-artifact methods are *all* human-source and mostly human-review, and the more iterative they are the more human authorship they consume. Modernising the form does not touch the argument.

**Agents need more specification, not less.** Often true, and unopposed. Machine-checkable boundaries should be *more* numerous under this proposal, because they carry assurance load the human previously carried badly. The dispute is over who authors the intent layer and whether anyone inspects, not over how many boundaries exist.

**The premises support "research assists the human", not "research replaces the human".** The strongest objection to §7.4. It is answered only if elicitation is *invalid* rather than lossy against a tacit, distributed, conflicting, self-altering target — and §5's argument for that is an inference from the literature, not a measurement. If the informant retains genuine private information no corpus contains (§14's residual), assistance is the right conclusion and replacement is overreach. D1 is the discriminating test, and until it runs "assists" remains a live reading of the same evidence.

**"Defect injection" overstates it: a wrong requirement is a mistake, not an injected defect.** The objection to §7.5, and it turns on amplification. If a wrong requirement were caught downstream it would be an ordinary mistake. The claim is that it is not caught but *confirmed*, because every downstream stage — decomposition, design, test generation, conformance checking — propagates it faithfully, and faithful propagation of an error is amplification. D4 is the test: seed a known-wrong entry and measure how far it travels before anything detects it. If elicited-arm defects are caught as readily as derived-arm ones, the amplification claim is wrong and §7.5 reduces to revision 2's weaker position.

**Some check beats no check.** The most intuitive objection to §7.6 and the most misleading. It compares review against nothing, when the correct comparison is against **what the same resources buy in engineered assurance** (§11, layers 2 and 5) — and the shape of that assurance is now measured rather than assumed: symmetric multi-agent debate fails to consistently beat single-agent baselines across five frameworks and nine benchmarks, while **asymmetric critique with the evaluator structurally separated from the generator works**, self-evaluation bias being real and documented (ICLR 2025; Jan 2026; Anthropic, Mar 2026). Independence is bought by separation of inputs, tools and success criteria, not by agent count. A review step that changes a small fraction of outcomes, imposes M2 replan cost on the rest, applies a known −6%-of-scale provenance penalty (§7.7), and corrupts the preference model on every correction is not obviously better than no step. The objection also ignores that M3 is negative-sum. Sign unknown; D6.

**The largest 2026 study of AI code review concludes human oversight remains critical.** True, stated in full at §7.7, and it is the strongest current reason to think §7.6 is wrong. The construct response — review bots on diffs are not an agent team with a research phase, an independent evaluator and lifecycle ownership — must be judged on its merits, not accepted on assertion, and BS9 commits the paper to a randomised replication. The complexity-inflation finding is the part that survives the grader-bias objection and it is the part the paper is most exposed to.

**GDPval refuted the capability premise in October 2025.** It did, on the best instrument in existence, and §7.7 says so without hedging. What follows is that the question is open on a fast-moving quantity — the refutation is 9.5 months old, the contrary figure is an unreplicated vendor number, and the independent instrument dropped the human arm. It does not follow that the October result was wrong, and the paper does not claim it was.

**Derived intent inherits corpus bias; elicited intent at least reflects a real stakeholder.** A real cost, honestly. Taste mining converges on category median; collective-wisdom mining launders popularity into authority; failure corpora over-represent published failures. The defence is not that derivation is unbiased but that its bias is *recorded and contestable* where the informant's is invisible even to them. Whether that trade favours derivation is D2, unmeasured, and the objection stands until it runs.

**The corpus is a poisoning surface.** Correct and largely unaddressed. Skill registries, third-party corpora and community sources are attacker-reachable, and derived intent makes them an input to the highest-leverage object in the system — indirect prompt injection relocated from execution to intent, where it is durable and where §7.5's amplification works for the attacker. Provenance requirements on mined entries are necessary and not yet specified. Note that this objection does *not* argue for a human reviewer: a person cannot detect a poisoned entry buried in a mined corpus either, and believing otherwise is M6 in advance.

**Without a human author there is no shared referent and agents fragment.** Addressed in §10; it constrains the architecture rather than the thesis. If a shared authoritative derived object cannot be built, the objection wins on engineering grounds regardless of the epistemics.

**Regulated domains require human-authored or human-inspected specifications.** Frequently asserted, not established here (§12). What regimes demonstrably require is existence, properties, traceability and an accountable party. The authorship and inspection claims need clause-level evidence this paper does not have, in either direction.

**Removing review removes accountability.** No. Accountability requires a named party with standing to be sanctioned, authority to have refused and to reverse, a record of what was decided on what derivation, and an artefact adequate for informed acceptance of risk. **It does not require that the party personally verified the work** — an executive signs financial statements they did not compute. Operationalising "understands what they are signing" as inspection is the four-step slide by which the refuted quality claim re-enters a design that had correctly rejected it, and §9's ratification-is-not-inspection rule is the break.

**Living artifacts are specifications under another name.** Substantially true in the broad sense; the novelty claim now rests on source and sign, not form. If derived intent cannot be operationally distinguished from a well-run evolving specification — derivations unrecorded, normative flags absent, a human authoring entries anyway — the distinction collapses and the claim fails.

## 14. Limitations

This paper does not establish: that specifications generally reduce quality; that SDD is uniform; that runtime evidence replaces contracts or assurance cases; that adaptive agent teams are reliable; that derived intent outperforms elicited intent; that human-authored intent is a net defect injector — it *claims* it and specifies the test; that human review of agent-led work is net-negative — same; that agents can discover contested human values; that regulated artifacts may be omitted or that any regime permits derived authorship; or that the proposed system is cheaper or safer.

The literature map is purposive, not systematic. Its agent-era citations are explicitly historical and carry no current inferential weight. Its human-factors citations are old by design, admitted under §7.2's asymmetry, and two are owed verification against the admissibility ledger. Its central new arguments (§7.4, §7.5) are deductions from premises drawn from the requirements-engineering literature, not measurements — and deductions inherit the imprecision of their premises, which here are qualitative survey and reflective-practice findings rather than quantitative ones. **The paper's thesis is stronger than its evidence, and it says so here rather than hoping the reader does not notice.**

**Three concessions from the capability scan, recorded so they are not lost in the argument.** The capability premise was falsified on an independent blind human-comparator instrument in October 2025, and the only contrary figure is an unreplicated vendor number (§7.7, BS18). The largest current measurement of AI code review concludes human oversight remains critical, and its complexity-inflation finding survives the grader-bias objection (§7.7, BS9). And the paper's central mechanism has **no prior art**: judgment mining is unbuilt, taste mining is research-stage and regressing in production, and constraint mining is warm-start only — the classes that automated are the ones with deterministic verifiers, which derived intent by construction lacks (BS19).

**One inferential move should be scrutinised as the paper's weakest.** §7.7 argues that missing evidence is not neutral ground because the only available instrument reads low for one side. That rests on a measured bias in human graders rather than on optimism, but it is still an inference from an absence, and a reader may reject it. If rejected, the untested dimensions revert to genuinely open and the paper's position on them becomes "unknown" rather than "the human default is unearned" — which weakens the framing without touching §7.5's amplification argument or §7.6's mechanisms.

**A hazard the scan flags and this paper obeys.** The 2026 benchmark-aggregator layer republishes leaderboard figures that do not reconcile — the same model family appears at 64.3%, 80.9% and 96% on the same benchmark in sources dated within three months of each other. No number from that layer is cited here, and none should be cited in future revisions without a primary source.

**One residual is conceded outright.** Where a stakeholder holds genuinely private information that exists in no corpus and produces no signal — an unannounced strategic intention, a relationship constraint, an unpublished commitment — elicitation is the only channel, and no research substitutes for it. This is a **complementarity** claim, and the one form of complementarity that survives the strong claim, because it is not a claim about the model reasoning worse but about an access path. It is also not a *loop*: it is a one-time input, not a recurring position in the execution path. Its scope is narrow, its size unmeasured, and it must not expand into a general licence for elicitation or for review.

## 15. Evaluation and provisional rejection agenda

### 15.1 The discriminating experiment

**Design.** Same seed. Same agent team, harness, model and tool authority. Random assignment. Task classes stratified by novelty, consequence and reversibility, pre-registered.

**Arms.** **S0** derived intent, no human intervention, ratification without inspection. **S1** derived intent, HITL — blocking human approval of the intent object and before release. **S2** derived intent, HOTL — monitoring, may intervene at any time, does not block. **S3** elicited human-authored intent with agent execution (the conventional comparator).

**Primary outcomes.** Output quality by provenance-blinded expert rating; wall-clock time to delivery; downstream defect rate over a pre-declared observation window.

**Secondary outcomes.** Ambiguity resolution, rework, escaped defects, security events, traceability, unauthorised drift, intervention change-rate, total cost, recovery time, decisions per human-minute.

**Three specifications that are routinely fudged.** *Blind grading*, because the AI label alone is worth −0.42 on a 7-point scale and the penalty is largest under exactly the careful processing an expert grader applies (§7.7). *Matched money, not matched time*, because throughput is settled and uncontested — a time-matched design silently concedes it and then measures something else. *Best available instrument on both sides*, because comparing a bare model to a tooled human tests the harness rather than the claim, and the harness alone is worth +5 to +10 percentage points.

**Blinding and its limits.** Raters blinded to arm; participants cannot be, which is a genuine and unfixable validity threat, since an intervener who knows the thesis may intervene differently. Pre-registering intervention policy rather than leaving it to discretion partially mitigates and should be reported as a limitation regardless.

**The refuting result, named in advance:** *human-intervened arms (S1 or S2) beating S0 on output quality at acceptable latency cost, or S3 beating S0 on downstream defect rate.* If that is what the data shows, this paper is wrong, and the correct response is to say so rather than reclassify the finding as a harness artefact. S0 and S1 statistically indistinguishable would also refute the strong form, returning the paper to revision 2's weaker "wrong source, neutral sign" position.

### 15.2 Studies owed

- **D1 — Source.** Derived versus elicited intent, scored against later revealed stakeholder preference on held-out cases by a common rubric.
- **D2 — Recorded versus invisible ambiguity.** Disagreement and rework across arms.
- **D3 — Acceptance criteria.** Do derived criteria predict real acceptance better than elicited ones?
- **D4 — Amplification.** Seeded-defect propagation: introduce a known-wrong intent entry into each arm; measure distance travelled before detection and what detected it. The cleanest test of §7.5.
- **D5 — Intervention timing.** Early-blocking versus late-monitoring, same seed; tests the predicted HITL/HOTL ordering.
- **D6 — Signal corruption.** Longitudinal: derived-intent accuracy on held-out artefacts across runs, in a stream admitting human corrections versus one that does not. The compounding mechanism; needs the longest window.
- **D7 — Regulated authorship.** Clause-level review of DO-178C, IEC 62304, ISO 26262 and EU AI Act high-risk obligations for an explicit human-authorship or human-inspection requirement as distinct from accountability.
- **D8 — Cold-start constraint mining.** From a one-line seed and **no supplied requirements**, the agent researches the domain and emits a non-functional / compliance / security-baseline set. Blind-compare against a domain expert's set on coverage, precision, and post-hoc regret — which omitted constraint later bit. All existing requirements-extraction work starts from supplied functional requirements and therefore does not test this (§7.7).
- **D9 — Architecture, with the human arm restored.** R2ABench's 68 projects, N practising architects given the same PRD and a matched **money** budget, blind-graded on requirement coverage, traceability and a 12-month change-cost proxy. The rubric and failure taxonomy already exist; only the human arm is missing.
- **D10 — Code review, randomised.** The randomised replication of arXiv 2603.15911 that BS9 turns on: frontier agent team with a research phase and an independent evaluator, versus human review, measuring adoption, correctness of unadopted suggestions, and complexity and size deltas.

### 15.3 Provisional rejection criteria

Not yet preregistered falsifiers. "Completeness", "disproportionate delay", "superior assurance", task classes, minimum effect sizes, observation periods, severe-tail treatment and decision thresholds must be operationalised before testing.

- **BS1 — Prior completeness (form).** Weaken if increasing verified completeness consistently improves risk-adjusted outcomes without disproportionate delay.
- **BS2 — Discovery.** Weaken if supposed emergent discoveries are mostly foreseeable omissions competent specification work captures. *Double-edged: if competent research would have caught them, this strengthens the source thesis while weakening the emergence framing.*
- **BS3 — Human bottleneck.** Weaken if spec-centric teams sustain agent parallelism with stable or declining human effort.
- **BS4 — Control illusion.** Weaken if runtime evidence adds little predictive or preventive value after controlling for specification quality.
- **BS5 — Layered alternative.** Reject where it increases unauthorised drift, security failure, inconsistency, cost, or recovery time.
- **BS6 — High-assurance boundary.** Retain strong specification-first methods where they yield superior assurance; weaken only if adaptive alternatives match assurance with less effort.
- **BS7 — The source thesis.** Reject §7.4 if derived intent matches later revealed stakeholder preference *worse* than elicited intent (D1).
- **BS8 — The sign thesis (primary).** Reject §7.5 if seeded intent defects are caught as readily in elicited arms as in derived arms, or if S3 outperforms S0 on downstream defect rate (D4, §15.1). Amplification is what makes human authorship *negative* rather than merely worse, and without it the paper falls back to revision 2.
- **BS9 — Review.** Reject §7.6 if S1 or S2 beats S0 on quality at acceptable latency (§15.1). Weaken to "review is neutral" if indistinguishable. **Also reject if D10 reproduces the 2026 complexity-inflation and adoption-gap findings on frontier-agent work with a research phase and an independent evaluator** — that is §7.7's construct argument being tested rather than asserted, and the paper is committed to the outcome.
- **BS10 — HITL/HOTL ordering.** Reject the predicted ordering if late intervention costs less than early intervention (D5).
- **BS11 — Signal corruption.** Reject M3 if admitting human corrections does not measurably degrade derived-intent accuracy over time (D6); strengthen sharply if it does.
- **BS12 — Acceptance criteria.** Reject the §7.4 claim that acceptance criteria are properly an output if derived criteria predict real acceptance worse than elicited ones (D3).
- **BS13 — Assists versus replaces.** Weaken to "research-assisted elicitation" if hybrid arms outperform derivation alone by a margin derivation cannot close with better mining.
- **BS14 — Corpus integrity.** Reject derived intent for any deployment context where mined-entry provenance cannot be established, since a poisoned intent layer is a durable compromise of the highest-leverage object in the system.
- **BS15 — Shared referent.** Weaken §11 if multi-agent teams operating from derived intent show higher interpretive divergence than teams operating from a common human-authored document.
- **BS16 — Regulated authorship.** Retain human authorship or inspection wherever clause-level review of an applicable regime demonstrably requires it, as distinct from requiring accountability (D7). The paper's scope excludes those domains until that review is done.
- **BS17 — The dated-measurement rule.** Reject the rule if 2026 measurements, once gathered, systematically reproduce the assistant-era findings this paper set aside; that would show the exclusions were motivated rather than principled.
- **BS18 — The capability premise, on its own best instrument.** §7.4 and §7.5 depend on the premise that research outperforms the informant, which in turn depends on current model capability. Reject if an independent, blind, human-comparator re-run of GDPval at 2026 capability puts human experts ahead. **That instrument said exactly this in October 2025**; the only contrary figure is an unreplicated vendor number, and the independent replication dropped the human arm. Restoring it is the single highest-value experiment bearing on this paper.
- **BS19 — Verifiability of the second kind of mining.** Reject the architecture of §11 if no verifier can be constructed for taste, judgment or constraint mining — that is, if D1, D3 and D8 cannot be operationalised into a score a mining loop can optimise. The scan's finding that only the deterministically-verifiable mining classes have automated is either a historical accident or a structural limit, and BS19 is where that is decided.

## 16. Conclusion

The defensible claim was never that specifications are obsolete. Contracts, invariants, interfaces, tests, hazards, formal models and regulated artifacts survive intact, and under agent-led delivery they matter more, because they carry assurance load a human reviewer was nominally carrying and mostly was not.

What does not survive is the human as author or as inspector. The requirements-engineering literature has said for twenty-five years that decision-relevant knowledge is tacit, distributed, conflicting and altered by the system itself — which is to say the informant is not an oracle for the thing being asked. Asked anyway, the informant does not return nothing; they return something, unlabelled, shaped by recency, fatigue and politics, and it is written down with the authority of a requirement at the point of highest leverage in the system, where every downstream derivation inherits it and every downstream check confirms it. That is not a bottleneck. **It is a defect injection point**, and its expected sign is negative. The same argument applies to review, which is authorship at a later timestamp: six separable mechanisms of harm, of which signal corruption is the one that compounds, and of which in-the-loop and on-the-loop failures are distinct enough that the standard reform from the first to the second is expected to make things worse.

What survives at the human boundary is **ratification** — a named party accepting stated residual risk on stated grounds, with real authority to refuse and reverse, and a record. That is a legitimacy operation and it does not require re-deriving the work. Conflating it with inspection is the route by which a refuted quality claim walks back into a design that had correctly rejected it, and the flagging of normative entries is the mechanism that keeps the two apart.

Whether derived, unreviewed governance is better remains an empirical question, and the current evidence does not settle it in either direction. Machine-designed harnesses beat human-designed ones in a dated blind comparison, and the human evaluator is a measurably biased instrument whose bias grows with care — both support the argument. The largest 2026 study of AI code review concludes human oversight remains critical, and the last independent blind comparison of professional deliverables put human experts ahead — both cut against it. And the paper's own central mechanism has no prior art: judgment mining is unbuilt, taste mining is regressing, and the mining classes that automated are precisely the ones with deterministic verifiers, which derived intent lacks.

That is not a reason to keep the human as author by default, because the default was never earned — it was assumed, in a literature that never had to defend it (§4). It is a reason to build the verifier before the mechanism and to run the experiments that do not yet exist: restore GDPval's human arm, add practising architects to R2ABench, add human designers to Design Arena, seed a known-wrong requirement and measure how far it travels. BS8, BS9 and BS18 are the falsifiers, §15.1 is the study, and the architecture must be allowed to lose.
