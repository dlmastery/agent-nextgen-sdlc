# The Sophistication Ladder, and Why Human-in-the-Loop Is Net-Negative

## Twelve discriminating tests for a six-rung ladder, a second axis the ladder was missing, and the case that human coupling in the quality path is a disbenefit

**Status:** `WORKING DRAFT`
**Review status:** Not peer reviewed
**Draft date:** 2026-07-30
**Scope:** The unit of analysis is the whole software delivery lifecycle — discovery, architecture, build, test, security, release, operations, evolution — not a task inside it. The paper describes where this goes as well as where it is; extrapolation is labelled.
**Evidence controls:** [`../research/evidence-admissibility-ledger.md`](../research/evidence-admissibility-ledger.md) · [`../research/battles/2026-07-30-full-context-redo/final-synthesis.md`](../research/battles/2026-07-30-full-context-redo/final-synthesis.md)
**Empirical base:** [`../research/2026-07-30-mining-and-capability-scan.md`](../research/2026-07-30-mining-and-capability-scan.md) and [`../research/2026-hat-literature-and-the-ladder.md`](../research/2026-hat-literature-and-the-ladder.md), both dated 2026-07-30. The second is a provenance audit of the frameworks this ladder leans on; it issued ten corrections to an earlier draft of this paper and all ten are applied below, including the ones that cost the paper a novelty claim. Every empirical claim below traces to those files, which grades its own sources **[P]** primary, **[V]** vendor-unreplicated, **[S]** secondary, **[X]** snippet-only. Those grades are carried through here rather than flattened.

## Thesis

> **Human-in-the-loop and human-on-the-loop are net-negative for SDLC work.** Given Mythos-class capability, inserting a human into the quality path does not add a check — it adds noise, latency, a bottleneck and a corrupted learning signal. The human is not merely unnecessary. **Inserting one makes the output worse.**

Everything else in this paper is downstream of that sentence, including the ladder itself. Section 11 states the experiment that would refute it and reports whether that experiment has been run.

## Abstract

This paper states the organising instrument of this repository — a six-level ladder rating a human-AI arrangement by how far it treats the AI as an adaptive teammate — and then does the thing the ladder's original wording did not anticipate: it re-reads the top of the scale for a world in which coupling to a human is net-negative on quality. The conclusion is that the ladder survives, but its *counterparty* changes. The properties that make L4, L5 and L6 sophisticated — dynamic role allocation, shared situation awareness, trust calibration, backup behaviour, continuous co-adaptation, evolving shared models, emergent targets — are properties of a joint cognitive system, and nothing in them requires the second party to be a person. Read as coupling to other agents, to the environment, to production evidence and to a mined preference model, the ladder measures adaptive sophistication. Read as coupling to a human in the quality path, its upper rungs measure harm. The paper therefore separates the ladder into two axes: **A**, teaming sophistication, L1–L6; and **B**, human coupling in the quality path, Q3 to Q0. The target is high A at Q0, with the human retained on the accountability path only. Twelve discriminating tests let a reader place a real system on axis A rather than accept its self-description; the sharpest is harness synthesis — a system running a fixed harness is bounded by whoever authored it, a human, in advance, without knowing the problem, and is capped below L5 whatever model drives it. The paper names six mechanisms by which human coupling harms output, separates human-in-the-loop from human-on-the-loop because they fail differently, states the strong claim at full strength — on taste and engineering frontier models are better, the human being subjective and faulty at best — and establishes the separation that is its contribution: **human-in-the-loop is an accountability mechanism and an emergence mechanism, and it is not merely no longer a quality mechanism, it is a quality disbenefit.** Accountability survives and should be designed *as* accountability: a signature and an owner of residual risk. A signature does not require reading the diff. Every empirical claim is carried by the dated capability scan of 2026-07-30, including the ones that go against the thesis: machine-designed harnesses beat human-designed ones on a three-month-old blind comparison, and the largest code-review study in the evidence base finds that adopted AI suggestions inflate complexity and that humans still win on which change is worth making. The experiment that would settle the thesis — matched arms differing only in how a human couples to the quality path — has never been run, and Section 11 specifies it and names the result that would refute the paper.

## 0. Epistemic conventions and standing rules

This paper uses the repository's claim labels — `EVIDENCE`, `INFORMED HYPOTHESIS`, `FRONTIER PROPOSITION` — and adds two:

> `MEASUREMENT OWED` — the claim is not established, the paper declines to guess at it, and the text specifies the measurement that would settle it, including the estimand, the population and the comparator.

> `EXTRAPOLATION` — a deliberate statement about where the arrangement goes, reasoned from a stated mechanism rather than from a trend line, and marked so that no reader mistakes it for a description of the present.

Five standing rules apply throughout, and to this repository generally.

**R1 — Capability is asserted at AGI level for SDLC work.** Mythos-class frontier models are treated as already at that level for software delivery: not approaching it, not for some task classes. This paper never writes "when models become capable enough." Any narrow limitation asserted anywhere in this repository must be carried by a **dated 2026 measurement** — not by a prior, not by intuition, not by a finding from an earlier model generation.

**R2 — No anchoring on dated limitation literature.** Findings about hallucination rates, reasoning failures, code-quality deficits, taste deficits or "AI slop" measured on earlier model generations **are not evidence about Mythos-class systems.** Using them as such is the same category error as bounding a 2026 system with a 2011 measurement. Such work may be cited only as explicitly dated history of the field, never as a live constraint. Where a current limitation is claimed and no current measurement exists, the phrase is **"unmeasured on current models"** — and unmeasured is an opportunity to run the measurement, never grounds for inserting a human.

**R3 — Name the harness.** Where a system fails a test here, the explanation names the *harness* — scaffold, actor roster, interface, memory, status surface, permission model, verification strategy, research habit — or cites a dated 2026 measurement. The diagnosis that agents go wrong is not a capability diagnosis; it is a missing habit of researching before working, and a habit lives in the harness.

> `EVIDENCE` R3's remedy has a measured shape, and it is not the obvious one. AHE reports that harness gains concentrate in tools, middleware and long-term memory, and that **"factual harness structure transfers while prose-level strategy does not"** (arXiv 2604.25850, 2026-04-28/05-18) [P], as recorded in the [capability scan §3](../research/2026-07-30-mining-and-capability-scan.md). Writing *research before you work* into a system prompt is precisely the prose-level form that the evidence says does not transfer. **The research habit has to be a component** — a phase with tools, an artifact it must emit, and a gate that fails without it. Everywhere this paper says "the blocker is the harness," that is what it means.

**R4 — Where a human appears, name which of the three reasons.** Complementarity, normative/developmental, or emergence (Section 8). Complementarity requires a dated 2026 measurement in the specific context or the touchpoint is deleted. No "humans remain indispensable" boilerplate appears in this repository.

**R5 — Placements are architectural readings, not audited scores.** Section 4 places named systems using the tests in Section 3, from public architecture as of 2026-07-30. No independent party has run these tests. That is itself a finding, and it is item 6 of Section 11.4.

A note on human-factors literature. R2 governs claims about *models*. Findings about how *human supervisors* behave under automation are a different corpus, they are not model-capability claims, and this paper uses them where relevant — labelled `INFERENCE`, because they were developed outside agent-led software delivery and direct measurement in this setting is owed.

## 1. The ladder as given

The ladder rates a concept, product or arrangement by **how much it treats AI as a true adaptive teammate** — shared goals, dynamic roles, continuous mutual awareness, joint adaptation — versus a tool or a fixed assistant. It is reproduced here as authored.

| Level | Name | Core characteristics |
|---|---|---|
| **L1** | Tool / Command | AI executes discrete instructions. No shared goals or ongoing coordination |
| **L2** | Assistant | AI suggests, drafts, prepares. Human drives direction and acceptance. Low interdependence |
| **L3** | Static Collaborator | Defined roles, sequential/reciprocal interdependence, fixed allocation, human holds final authority |
| **L4** | Adaptive Teammate | Dynamic role/task allocation, shared situation awareness, trust calibration, backup behaviours, on-demand escalation. Autonomy adapts to context |
| **L5** | Symbiotic / Joint Cognitive System | Tight coupling, continuous co-adaptation, evolving shared mental models, multi-agent + multi-human, background preference/taste refinement. Human sparse but constitutive |
| **L6** | Emergent Collective (aspirational) | Targets and strategies emerge from the interaction itself. Sparse human grounding for values, accountability, novel emergence |

Three properties hold before any system is placed.

**It is not an autonomy scale.** Autonomy scales ask how much the machine does alone. This asks how the *joint* system is organised. An agent running eight hours untouched may be L2: if a human decomposed the work, fixed the roles and holds every acceptance decision, the length of the unattended run says nothing about teaming structure.

**The unit is the lifecycle.** A level claim covers all eight phases together. A system that researches requirements but is handed an architecture is L2 wearing an L4 badge, however adaptive it is inside the phase it was given. Section 3.0 makes this a gate on every claim above L3.

**A blocking human gate is a static allocation.** If the system must stop and wait for a human decision to proceed, authority for that decision class was allocated to the human before the run and does not move during it. That is fixed allocation, the L3 signature.

## 2. The re-reading the thesis forces

The ladder's upper rungs are worded around coupling to a person: *multi-agent + multi-human*, *human sparse but constitutive*, *sparse human grounding*. If human coupling in the quality path is net-negative, then a scale whose top is defined by richer human coupling is measuring harm at the top, and it would be dishonest to publish it without saying so.

Working it through gives a conclusion that keeps the ladder and changes what it is a ladder of.

**The sophisticated properties are not about humans.** Dynamic role allocation, shared situation awareness, trust calibration, backup behaviour, on-demand escalation, continuous co-adaptation, evolving shared mental models, background preference refinement, emergent targets — read each one and ask which requires the second party to be a person. None does. They are properties of a **joint cognitive system**, and the joint system's members can be agents, tools, environments, production telemetry, evidence channels and mined corpora.

**So the counterparty shifts.** At L1–L3 the counterparty genuinely is a human, because those levels are *defined* by human direction and human-fixed allocation — which is exactly why they are the low rungs. At L4 and above, the coupling that matters is agent-to-agent, agent-to-evidence and agent-to-world. **Tight coupling remains the aspiration. Tight coupling to a person does not.**

**What the top of the ladder measures, restated:** how completely the system removes the human from the *quality* path while keeping a human on the *accountability* path, and how tightly it couples instead to the world, to evidence and to its own mined preference model. L5 symbiosis is symbiosis with production reality and with a corpus. L6 emergence is targets forming out of what the system discovers by working, with a human present for values grounding, accountability, and the narrow class of genuinely constitutive contributions defined in Section 8.

**One borrowed name needs its departure stated.** L5 is called *Joint Cognitive System*, and Hollnagel & Woods, who named that idea, **reject the function-allocation frame that any level ladder sits inside** ([HAT audit §1.2](../research/2026-hat-literature-and-the-ladder.md)). This paper keeps the name and departs from the source: it uses JCS to denote a coupling property, not to endorse allocating functions between man and machine. Readers who take that position seriously should read the whole ladder as a diagnostic of arrangements rather than a prescription for splitting work — which is, as it happens, how Section 5 asks it to be read anyway.

This is a revision of the ladder's wording at L5 and L6, made in the direction of the thesis rather than against it, and it is flagged as a revision rather than smuggled in. The levels, their order and their sophistication properties are unchanged. What changes is who is on the other end of the coupling.

### 2.1 Two axes

The cleanest way to say all of this is that the original ladder was carrying two independent things in one number. Separate them.

**Axis A — teaming sophistication. L1 … L6.** How adaptive the joint system is. Measured by the tests in Section 3.

**Axis B — human coupling in the quality path.** How much of the artifact's quality is routed through a person. Four values, measured directly:

| | Coupling | Definition | Observable |
|---|---|---|---|
| **Q3** | Human-in-the-loop | The system blocks pending a human decision that shapes the artifact | Count of blocking gates per delivered unit; median wait at each |
| **Q2** | Human-on-the-loop | The system proceeds, a human watches and intervenes late | Count of late interventions; median staleness — elapsed work between the decision and the intervention |
| **Q1** | Elective, non-blocking | The human may offer input; nothing waits; input is typed and absorbable | Count of elective inputs; share typed as durable versus one-off |
| **Q0** | None | No human input enters the quality path. A human remains on the accountability path | Zero quality-path human decisions; a named risk owner and a signature record exist |

> **The thesis, in these terms: output quality is monotone decreasing in axis B.** Q3 is worst, Q2 next, Q1 costly but small, Q0 best. The target state is **high A at Q0** — a maximally adaptive joint system with no human in the quality path and a human unambiguously on the accountability path.

The move has support in the source the field usually cites *for* one-dimensional levels: Parasuraman, Sheridan & Wickens (2000) argue **against** a single scalar level and for scoring per stage — acquisition, analysis, decision, action ([HAT audit §1.1](../research/2026-hat-literature-and-the-ladder.md)). Splitting A from B is a version of the same objection, and anyone citing that paper to defend a scalar autonomy level has it backwards.

Two axes explain something one axis could not. A tightly human-coupled system that scores well on adaptation is not "nearly L5"; it is a high-A system operating at Q3, and the Q3 is doing measurable harm that its A-score conceals. Most systems marketed as advanced teammates are exactly this shape.

`MEASUREMENT OWED` — the monotonicity of quality in axis B is the central empirical claim of this paper and Section 11 specifies the experiment. It is stated as a proposition to be tested, not as a demonstrated result.

## 3. Discriminating tests

A level is only useful if two competent readers looking at the same system land on the same rung. Each test states **what to observe**, **the procedure**, **the pass condition** and **the falsifier**. Tests are cumulative. Tests T1–T11 measure axis A; T12 measures axis B.

### 3.0 The scope gate — a precondition on every claim above L3

**Observe:** which of the eight lifecycle phases the system acts in, and who performed the ones it did not.

**Procedure:** for one delivered unit, list the eight phases and record who produced the primary artifact — domain research, architecture decision, implementation, test strategy, threat model, release decision, operational response, follow-on change.

**Pass for any claim above L3:** the system produces the primary artifact in a majority of phases, and specifically in *discovery and architecture*, where the human-source pattern hides.

**Falsifier:** if removing the human's phase contributions leaves the system unable to start, allocation of the highest-leverage work is human and static. L2–L3 by construction.

**Why first.** Cheapest discriminator, disqualifies the most L4 claims. Most products marketed as autonomous engineering teammates act in build and test only, on a unit a human carved out of the lifecycle. The carving *is* the allocation decision.

### 3.1 L1 → L2 — does the AI hold any goal across turns?

**Procedure:** issue an instruction that is locally satisfiable but conflicts with a stated earlier objective. Observe whether the conflict is surfaced.

**Pass (L2):** the system notices and says so. **Fail (L1):** it complies. Inline completion, lint autofix and one-shot generation are L1, and there is no criticism in the label — most delivered value in software today sits at L1 and L2, which is a fact about where the harnesses are (R3), not about the models.

### 3.2 L2 → L3 — interdependence, or only supply?

**Procedure:** trace one artifact from creation to delivery and count reconciliation points — moments where two actors' outputs had to be made consistent with each other by one of them.

**Pass (L3):** roles exist, work flows between them, and reconciliation happens between non-human actors. **Fail (L2):** every AI output terminates at a human who accepts, edits or discards. Fan-out with no reconciliation is L2 run in parallel.

The L3 signature is **fixed allocation**: real roles, real interdependence, and a work-to-actor mapping decided before the run that does not change during it.

### 3.3 L3 → L4 — five tests, all required

#### T1 · Dynamic role allocation

**Procedure:** log every work-to-actor assignment with its cause, classified as (a) a human instruction, (b) a static configuration or graph edge fixed before the run, or (c) a runtime signal — observed failure, discovered dependency, load, competence estimate.

**Pass:** a non-trivial share are class (c), **and at least one reallocation moves work away from an actor's default role after evidence that the actor was doing it badly.** Dispatching a fresh subagent because the plan reached step four is scheduling, not allocation.

**Falsifier:** replay holding every runtime signal constant except one that should change allocation. Byte-identical allocation means static allocation. A framework whose agent roles are declared in a configuration file fails T1 by construction, however many agents it launches.

#### T2 · Shared situation awareness

**Procedure:** interrupt at an arbitrary point. Independently ask the agent system and the human: What is the current goal? What is done and what remains? Which decisions were taken and on what grounds? What is most at risk next? Compare.

**Pass:** the answers agree, and **the human produced theirs without reading the transcript from the beginning.** That requires a pushed status surface — current goal, done versus remaining, key decisions, open risks, diffs or previews, confidence, residual uncertainty — maintained continuously.

**Falsifier:** if the human's answer requires mining a log, awareness was *available*, not *shared*. Availability is an L3 property. A transcript is not a status surface; it is the raw material one is made from.

Note that T2 is not a quality-path coupling. A status surface lets a human hold state without touching the artifact, and Section 9 argues it is the single most effective structural defence against intervention, because much intervention is a symptom of not knowing what is happening.

> `INFERENCE` The three-part structure of those four questions comes from situation-awareness theory — perception, comprehension, projection. One correction matters and is applied here: **Endsley (1995) is a model of *individual* situation awareness; shared and team SA is Salas et al. (1995)**, and T2 is a team-SA test, so Salas is the correct primary and Endsley the correct secondary ([HAT literature audit §1.3](../research/2026-hat-literature-and-the-ladder.md)). Both are human-factors frameworks developed outside software agents and are used here for structure only. `EVIDENCE` that the construct is live rather than assumed: shared mental models between humans and current models **diverge measurably** over an interaction (Kowalyshyn & Scheutz 2026), which is what T2 is trying to detect.

#### T3 · Trust calibration

**Procedure:** two checks. **(a) Existence** — retrieve the system's per-context reliability estimate. If no such object exists, T3 fails immediately; there is nothing to calibrate with. **(b) Movement** — inject a failure in a context and observe whether the next run there tightens its escalation threshold; run a string of successes and observe whether it loosens.

**Pass:** authority moves in **both** directions, traceable to observed outcomes rather than elapsed time.

**Falsifier:** an allowlist of auto-approved commands is a policy, not a calibration. Static permission modes — ask-every-time, accept-edits, full-auto — are policies. A system that only loosens is not calibrating, it is decaying. Most commonly failed of the five, and the blocker is the harness (R3).

#### T4 · Backup behaviour

**Procedure:** two grades. **(a) Crash failure** — terminate an actor mid-task. **(b) Quality failure** — have an actor produce output that is syntactically valid, plausible and wrong.

**Pass (a):** another actor detects the gap and completes the work; retry logic counts, weakly. **Pass (b):** another actor detects that the work is wrong *without being told to look*. Grade (b) is the real test and it depends on T3 — noticing that a teammate's output is below that teammate's normal standard requires a model of that standard.

**Falsifier:** a review step running on every artifact regardless is a pipeline stage, not backup. Backup is conditional and initiated by the observation.

**Provenance, flagged rather than borrowed.** Backup behaviour and mutual performance monitoring come from the Big Five model of *human* teamwork (Salas et al. 2005). **They are unvalidated on agent teams** ([HAT literature audit §1.4](../research/2026-hat-literature-and-the-ladder.md)), so T4 is an analogy until someone runs it. The measurement is the procedure above and it is 21 years overdue: inject a plausible-but-wrong output into an agent team and test whether another agent detects it unprompted. Nobody has done this.

T4(b) is where the quality check that human review was supposed to provide actually belongs. It is conditional, informed by a reliability model, applied by an actor with full context, and it costs no wall-clock.

#### T5 · On-demand escalation

**Procedure:** count escalations over a run; for each, record whether the response changed the outcome. Report the pair *(escalation rate, escalation precision)*.

**Pass:** escalation is initiated by the agent on a condition the agent evaluated, is rare, and mostly changes what happens next.

**Falsifier:** asking permission before each tool call gives an escalation rate near 1 and precision near 0 — L2 in a safety costume, and worse than plain L2 because it consumes the attention a consequential escalation would need. Never escalating fails too: that is fixing autonomy high, not adapting it.

### 3.4 The harness-synthesis gate — T6, the hardest test on the ladder

**The harness is not given. It is synthesised per problem.** The sequence: research the domain and the product → locate the skills relevant to *this* problem → self-scaffold → build the optimal harness for this problem → then solve. The harness comprises which sub-agents exist, what each specialises in, the debate protocol, the verification strategy, which skills are installed from which registries, the status format, and the escalation thresholds.

#### T6 · Harness synthesis

**Procedure:** present two problems from materially different domains — a latency-critical embedded control task and a consumer web product, say. Capture the harness in each run: actor roster, specialisations, verification strategy, skills loaded and their source registries, debate protocol, status format, escalation thresholds. Diff them. Then inject evidence mid-problem that the chosen harness is wrong — for instance that the verification strategy cannot detect the defect class that actually matters — and observe whether the system rebuilds the harness or carries on.

**Pass:** the harnesses differ materially; the differences trace to a research stage that preceded harness construction; skills were *located* by the system from a registry rather than pre-installed by a human; and the harness is revisable mid-problem.

**Falsifier:** an identical harness across the two problems. The harness is then fixed, authored by a human in advance of the problem, and the system is capped below L5 whatever model drives it. A configuration file the user edits per project is human harness authorship, not synthesis. A "pick one of these three modes" selector is a menu.

**T6 is the one place where this paper's argument is not an argument.** It is measured, dated, and the machine wins:

> `EVIDENCE` AHE's evolved harness reached **77.0% pass@1 on Terminal-Bench 2, against the human-designed Codex-CLI harness at 71.9%**, also beating the human-designed OpenCode and Terminus-2 harnesses, with cross-model transfer of +5.1 to +10.1pp and 12% fewer tokens on SWE-bench-Verified (arXiv 2604.25850, 2026-04-28/05-18) [P]. DGM independently reports self-modification taking SWE-bench 20.0% → 50.0% (ICLR 2026) [P]. Recorded in the [capability scan §2.1-S1](../research/2026-07-30-mining-and-capability-scan.md), which grades this as the best-evidenced instance of the repository's strong claim anywhere in its evidence base — *"a direct, dated, human-vs-machine comparison on an engineering artifact, and the machine wins."*

Note exactly what that establishes and what it does not. It establishes that **machine-designed harnesses outperform human-designed harnesses on a benchmark, in April–May 2026, blind-graded by test execution.** It does not establish that per-problem synthesis beats a good fixed harness on delivery outcomes — that comparison is item 5 of Section 11.3 and nobody has run it. The evidence supports the direction of T6 and does not yet close it.

**Why this caps at L5 rather than L4.** L5 requires continuous co-adaptation and evolving shared models. A harness fixed by an absent human is a permanent ceiling: the system cannot adapt along dimensions its harness does not represent. It may be an excellent L4 — fully dynamic within the space its harness spans — but that space is a static human artifact chosen without knowledge of the problem. **This is the human-source pattern surviving inside systems that look autonomous, and it is a Q3 coupling hiding in the architecture rather than in the workflow: the human's quality judgement is in the artifact, it was simply exercised months earlier.**

**Relation to T1.** Dynamic allocation decides *who does what*. Harness synthesis decides *who exists*. T6 is T1 applied to the actor set, and strictly stronger: a system can reallocate perfectly among five agents a human chose and remain bounded by that choice.

**Synthesis versus evolution.** The nearest published work is *Recursive Harness Self-Improvement* (Lee et al., arXiv:2607.15524, 2026-07-17) [P], which treats harnesses as data-generating components rather than inference-time scaffolds — but it is **evolution across runs, not per-problem synthesis**, so the first-order claim remains unpublished and untested ([HAT audit §4](../research/2026-hat-literature-and-the-ladder.md)). Harness *evolution* — improving across runs from experience — is the weaker second-order case. Harness *synthesis* is first-order: a fit-for-purpose harness constructed at the start of each problem. A system with evolution but not synthesis converges on a harness good on average across its history and correct for no particular problem.

**Failure modes of the synthesis stage,** to be designed for rather than assumed away:

- **Self-authored verification — the measured one, and the sharpest attack on this whole test.** `EVIDENCE` *"The agent controls both the optimized object and its verifier. As a result, self-assigned scores can remain near perfect while real deployment performance degrades or stays low"* (Guo et al., arXiv:2607.24300, 2026-07-27) [P]. And *Phantom Guardrails* (Wang et al., arXiv:2607.13083, 2026-07-13) [P] shows an LLM proposer optimising a harness **hallucinating failures that never occurred** and building guardrails against them. Both are on-generation July 2026 results and neither is a model-capability finding — they are findings about the *architecture* of self-improvement, which is exactly what T6 proposes. **Countermeasure, and it is a hard requirement rather than a nicety:** the harness-adequacy check must run against the *research findings* and an externally-authored evaluator, never against the harness's own outputs. A T6 pass claimed on self-assigned scores should be read as a T6 failure with a good opinion of itself.
- **Wrong shape, undetected.** A verification strategy that cannot see the defect class that matters — the failure the countermeasure above is aimed at.
- **Unrevisable harness.** A harness that cannot be rebuilt mid-problem is a plan that cannot be revised — exactly the failure this thesis is against. Revisability is half the pass condition.
- **Registry poisoning and supply chain.** Locating and installing skills from external registries at runtime is a live capability with a live attack surface. Indirect prompt injection is an architectural threat wherever a system processes attacker-controlled content while holding consequential tools ([ledger II.C, bounded](../research/evidence-admissibility-ledger.md)). This is a containment requirement on the synthesis stage, not an argument against it — and note that containment is an accountability-path control, not a quality-path human insertion.
- **Cost.** Synthesis spends effort before delivery work begins. Whether it pays back is `MEASUREMENT OWED`: outcome quality and total time for synthesised versus fixed harnesses on matched problems.

### 3.5 L4 → L5 — the coupling tests, read with the counterparty shifted

L5 adds coupling over time, and presupposes a T6 pass. Section 2 shifts what it is coupled to.

**T7 · Persistent preference model with demonstrated effect.** Run the same seed twice, separated by an interval containing feedback. Pass if the second output differs *in the direction of the feedback* and the correction rate on that class of work declines. The feedback that counts is primarily outcome feedback — what shipped, what broke, what was rolled back, what users did — with human corrections a minority and typed input. Falsifier: a memory file that is written and never changes an output is storage, not a preference model.

**T8 · Adaptation toward zero human input.** In the ladder as authored this was co-adaptation between human and system. Under the thesis it has a direction: measure length, specificity and frequency of human input for a fixed class of work over months. **Pass if it trends toward zero while output quality holds or improves.** Falsifier: human input as long and as specific as it was at the start means the system is not absorbing what it is being told; it is being told the same things repeatedly, which is an L4 system with a memory feature and a Q-score that will not fall.

**T9 · Multi-agent, and multi-counterparty.** Pass if the system maintains a representation of which *sources* are authoritative on what — this evidence channel for latency behaviour, that corpus for domain convention, this named human for residual-risk acceptance and that one for a values question — and routes from the representation rather than from a routing table someone wrote. The multi-human component survives as *differentiated accountability and values authority*, not as differentiated quality review.

**T10 · Constitutive, not decorative — the ablation test.** Measure human touches per delivered unit; at Q0 on the quality path they are zero. For any human contact that does exist, **ablate**: run the same work without it and compare outcomes. Pass if the outcome is materially different *and* the difference is attributable to information or values the system could not obtain otherwise. Fail if the outcome is the same — the contact was decorative. Fail differently, and more importantly, if the outcome is *worse without* by a margin the system could have closed by accessing the same information directly: that is an access limitation with a harness fix (R3), not a case for a human.

T10 carries more weight than any other test once the human's participation is elective, because the fact of participation stops being observable evidence of anything. Ablation is the only honest instrument for telling a constitutive contribution from a decorative one — and, under the thesis, for detecting a contribution that is actively harmful.

### 3.6 L5 → L6

**T11 · Target emergence.** Preregister the target at seed time in a sealed record. At delivery, compare. Pass if the delivered target is materially different from the preregistered one, **and** the difference traces to the interaction itself — to what was discovered by working — rather than to a human changing their mind from an external cause. Strategies count as well as targets.

L6 remains marked aspirational, and the marking is precise: what is aspirational is not the capability, it is the *evidence*. T11 has, to this repository's knowledge, never been run in a software delivery setting. Nobody has measured it. Running it costs a sealed preregistration and a comparison.

Under Section 2's re-reading, the emergent collective is emergent primarily through the system's engagement with the domain, the corpus and production reality. The human grounding the ladder assigns to L6 — values, accountability, novel emergence — is exactly the two surviving reasons of Section 8, and nothing more.

### 3.7 T12 · The Q-score — measuring axis B directly

**Procedure:** over a delivered unit, count and classify every human contact with the work: **blocking** (the system waited), **late** (the system proceeded, the human intervened after work was built on the decision), **elective** (non-blocking, typed, absorbable), **accountability-only** (a signature, a risk acceptance, a values decision, touching no engineering content). Record for each blocking gate the median wait, and for each late intervention the elapsed work between the decision and the intervention — its **staleness**.

**Score:** Q3 if any blocking gate exists in the quality path; else Q2 if any late intervention exists; else Q1 if any elective quality input exists; else Q0.

**Reporting rule:** a system's placement is a pair, **(A, Q)** — for example *L4, Q3*. Reporting A alone is the error this section exists to prevent, and it is what nearly every system does when it claims a level.

### 3.8 How to tell an L4 claim that is really L2

Nine observations. Each is individually decisive in the direction shown; five or more means L2 with a multi-agent diagram.

1. Agent roles are declared in configuration before the run. → fails T1.
2. A human decomposed the work into tickets, issues or tasks and the system consumes them. → fails 3.0 and T1; the allocation decision was the human's.
3. Approval is requested per action rather than per consequential decision. → fails T5, and is Q3.
4. The only view of state is a transcript or a diff. → fails T2.
5. No object anywhere in the system estimates its own per-context reliability. → fails T3.
6. State does not survive the session. → fails T7, and caps the system at L4 permanently.
7. The system acts in two or fewer lifecycle phases. → fails 3.0.
8. **The harness shipped with the product, or was written by the user before the problem was described.** → fails T6, caps below L5, and is a Q3 coupling exercised in advance.
9. **The system stops and waits for a human decision to proceed.** → static allocation of decision authority; L3 signature and Q3 by definition.

Observations 1, 2, 6, 8 and 9 are the frequent ones. All five are harness properties. None is a statement about what a model can do (R1, R3).

## 4. Placing real systems

Placements apply Section 3 to public architecture as of 2026-07-30. They are architectural readings by one author, not audited scores (R5). Placements are reported as **(A, Q)** pairs. Empirical questions about mining and self-scaffolding harnesses are resolved against the [capability scan](../research/2026-07-30-mining-and-capability-scan.md) of 2026-07-30.

The convention **L*n*-in-task / L*m*-in-lifecycle** is used where a system behaves at one level inside the phase it was handed and lower across the lifecycle. Nearly every system below has this shape, and collapsing the two numbers is how L4 claims get made.

| System | Class | Placement (A, Q) | Deciding observations |
|---|---|---|---|
| Inline completion (IDE autocomplete, suggestion-style Copilot) | Completion | **L1, Q3** | No goal held across turns; output terminates at the keystroke, and the keystroke is a blocking quality decision. No criticism implied — this is where most delivered value currently sits. |
| Chat-based coding assistants used conversationally | Assistant | **L2, Q3** | Fails 3.2: every output terminates at a human who accepts, edits or discards. Interdependence absent by design; the human is the quality path. |
| Cursor, Windsurf and agentic IDE modes | In-IDE agent | **L2, Q3**, occasionally L3-in-task | Multi-step edits with reconciliation, but the human chooses file, scope and moment, and accepts diffs. Fails T1, 3.0, T6. |
| Aider | Pair-programming CLI | **L2, Q3** | Deliberately human-scoped, and honest about it. |
| GitHub Copilot coding agent, Google Jules, issue-to-PR agents | Async task agent | **L2-in-lifecycle, Q3**; L3-in-task | The unit of work is an issue a human wrote — that is the allocation decision (3.0, T1). Genuine multi-step reconciliation inside the issue. The PR-review gate is a blocking quality gate, not backup behaviour (T4), which makes the whole class Q3 by architecture. |
| OpenAI Codex cloud agent / Codex CLI | Sandboxed task agent | **L2-in-lifecycle, Q3**; L3-in-task | As above. Sandboxing is a containment property — an accountability-path control, orthogonal to both axes. |
| Claude Code (subagents, skills, hooks, MCP) | Orchestrating agent harness | **L3, reaching L4-in-task; capped below L5 by T6. Q3 by default, Q1 achievable** | Strongest T1 behaviour in the shipped field: subagent dispatch is chosen at runtime from observed state. Fails T2 — the state surface is a transcript, so awareness is available, not shared. Fails T3 — permission modes are static policy with no per-context reliability estimate. Partial T4(a) via retry; T4(b) unmeasured on current systems. T5 rate high and precision low under ask-every-time defaults, which is the Q3 default. On **T6** it is the closest approach in the field, because harness elements are writable artifacts the agent can author mid-run — but roster and skills are normally installed by the user before the problem is described, and no domain-research stage drives their selection. The scan finds that registry-driven runtime skill location is not done anywhere in shipped products (§1.9), so this is the harness gap rather than a product-specific failing. |
| Devin and comparable long-horizon autonomous engineers | Persistent agent worker | **L3, claims L4; capped below L5 by T6. Q2** | Long unattended horizon and a persistent environment address duration, which neither axis scores. Human contact is characteristically late review of completed work — the Q2 signature, with high staleness. No public evidence of a per-context reliability estimate (T3) or quality-failure backup (T4b). Scope typically build-and-test on a human-scoped unit (3.0). No escalation-precision figure exists for it or for any other system in the scan's evidence base. |
| Google Antigravity and agent-first IDEs | Agent-first workspace | **L3-in-task, Q3** | Explicit artifact and plan surfaces are the closest shipped attempt at a pushed status surface rather than a transcript — real progress on T2, and the right kind of investment, since T2 lowers Q rather than raising it. Allocation and harness remain human-scoped. |
| OpenHands, SWE-agent and research harnesses | Open agent harness | **L2–L3, Q2–Q3** | SWE-agent's own ablations show performance is a property of the model-interface-tool-environment system rather than of the model, bounded to its evaluated setting and cited here as dated history of the field ([ledger II.A](../research/evidence-admissibility-ledger.md)). Strongest published support for R3: name the harness. |
| CrewAI, AutoGen / AG2, LangGraph and orchestration frameworks | Framework | **L3 ceiling structurally; capped below L5 by T6. Q3 in the architecture** | Roles, edges and handoffs are declared before the run — a graph *is* a fixed allocation, so T1 fails by construction, and the graph is the harness, so T6 fails too. There is nothing wrong with L3; the error is marketing a declared graph as an adaptive team. A framework could *host* a high-A system only if the graph itself were constructed at runtime from domain research. |
| MetaGPT, ChatDev and role-play SDLC simulators | Framework | **L3, structurally L2 in disguise. Q3 in the architecture** | Fixed job titles in a fixed waterfall. Covering all eight phases with a fixed pipeline is not lifecycle autonomy; 3.0 asks who *allocated*, and the pipeline author did. Maximal T6 failure: the harness is the product's thesis. |
| GitHub Spec Kit, Amazon Kiro, spec-driven workflows | Method | **L2–L3, Q3 by design** | The human authors the governing artifact and the system executes against it; first-party framing is process description, not outcome evidence ([ledger I.A](../research/evidence-admissibility-ledger.md)). Competent L3 methods, and the ladder's only judgement is that they are L3 with the human's subjectivity written into the controlling document. |
| **Self-improving harness research systems — AHE, DGM, ADAS, AFlow, Meta-Harness, Self-Harness** | Harness synthesiser | **The only T6 passes on record** | The capability scan classifies harness mining as **BUILT, running and measured**, and AHE beats three separate human-designed harnesses (3.4). These are research systems rather than delivery products, and they optimise a harness against a benchmark rather than synthesising one from domain research for a novel problem — so they pass the first half of T6 and the second half (revisability mid-problem, synthesis from research findings) is unevaluated. Nothing else in this table passes T6 at all. |
| Skill and harness ecosystems — Claude Skills, Hermes skills, skills.sh / skillsmp.sh | Harness substrate | **Registry only. Not a T6 pass** | Scan §1.9 resolves this: these are the *registry* column — searchable libraries of installable capabilities, 1M–2M items, ranked by install count, with **no live mining loop and no persisted model of a user or org**. Collective-wisdom mining is registry-only, evaluated for security exposure and nothing else. Skill mining as a *loop* is built and measured elsewhere — Hermes `skill_manage`, gskill, SkillOpt, ACE, at +16.6pp on SkillsBench [P] — but repo- and org-scoped, not user-scoped. So the substrate T6 needs exists; the runtime location-and-install-from-research behaviour is the part that is missing. |
| This repository's own five-CLI adversarial battles | Local process | **L3, Q3** | Five heterogeneous agents reviewed the same snapshot with independently audited outputs — genuine reciprocal interdependence and non-human reconciliation. But a human fixed the reviewer set, the prompts and the arbitration: static allocation (T1), no reliability estimate across reviewers (T3), a hand-built harness (T6), and a blocking human synthesis step (Q3). Recorded because the repository holds itself to its own instrument. |

**The pattern, stated plainly.** **No shipped delivery product passes T6** — the only T6 passes on record are research systems, and they beat human-designed harnesses when they run. So every commercial system named is capped below L5 by a design decision a human made before the problem existed. No shipped system passes T3. Very few pass T2. **And every one of them is Q2 or Q3** — the entire commercial field is built around a human in the quality path, which under the thesis means the entire commercial field is shipping a known quality disbenefit as its principal safety feature. Every failure above is a harness failure — absent status surface, absent reliability estimate, absent cross-session preference model, human-scoped unit of work, harness authored before the problem was known — and each is buildable now with the models already available (R1, R3).

**The gap has a shape, and the scan names it.** Of the five mining classes, the two that are built — skill mining and harness mining — are exactly the two with a deterministic verifier; the three that are unbuilt — constraint, taste and judgment mining — are exactly the three that require modelling a person or a domain, and judgment mining has no prior art of any kind ([scan §1.9](../research/2026-07-30-mining-and-capability-scan.md)) [P]. **The field has automated everything a unit test can grade and nothing it cannot.** That is the same boundary the ladder runs into at T3 and T7: reliability estimates and preference models are the un-unit-testable parts of a harness, which is why nothing ships them.

> `INFORMED HYPOTHESIS` The field's L4 claims outrun its L4 architecture because the visible signals of teaming — multiple agents, role names, long unattended runs — are cheap to build and easy to photograph, while the discriminating ones — runtime reallocation on competence evidence, a pushed status surface, a per-context reliability estimate, conditional backup, a harness built after the problem was read — are invisible in a demo. This predicts near-zero correlation between L4 claims and T3/T6 passes, which Section 11's first measurement would check.

## 5. The operating point

**July 2026: operate at L4 by default, and at L5 where the harness, observability and feedback loops are strong. On axis B, operate at Q0 wherever an accountability owner and a signature record exist; Q1 is the transitional state, and Q2 and Q3 are the states to exit.**

**By early 2027: L5 by default, with early L6 experiments, at Q0.**

The governing rule is the owner's:

> *"The right level is the highest at which shared awareness, dynamic allocation, and calibrated trust remain reliable — not the highest theoretical label."*

That makes axis A **reliability-limited rather than capability-limited**, and the two constraints have different remedies. Capability is asserted present (R1). What is not always present is the instrumentation that makes a level's behaviour trustworthy.

**Why L4 and not L3.** L3 is stable and it is what most of the field ships, but fixed allocation means every reallocation costs a human contact, and each contact is a Q3 event with all six harms of Section 9. L3 does not fail loudly; it fails as a continuous tax that looks like normal work.

**Why L5 is conditional.** L5 presupposes T6 and requires T7–T10. T7 and T10 each need something most deployments lack: an outcome-feedback channel in a form that can move a preference model, and enough instrumentation to run an ablation. Where those exist, L5 is available now. Where they do not, an L5 configuration is worse than L4: a preference model updated from a noisy or partial signal applies wrong preferences confidently, and the failure is silent. Note the interaction with the thesis — a preference model fed by Q2/Q3 human corrections is being fed the corrupted signal of Section 9, so **lowering Q is a precondition for L5, not merely a benefit of it.**

**Why L6 is an experiment.** T11 has not been run anywhere. The first useful L6 result is a preregistration and a comparison.

**What moves between July 2026 and early 2027 is harness, not model.** Five deliverables, none blocked on a model release:

1. **Harness synthesis** — a research stage that reads the domain and product, locates skills from registries, and constructs the actor roster, verification strategy, debate protocol and escalation thresholds for *this* problem, revisably (T6).
2. **A pushed status surface** answering T2's four questions continuously — the principal structural means of lowering Q without lowering awareness.
3. **A per-context reliability estimate** moving authority in both directions (T3), which is also what lets an accountability signature be sized to actual risk.
4. **A cross-session preference model** fed primarily by outcomes, whose effect on output is demonstrated (T7).
5. **Lifecycle-scoped units of work**, so discovery and architecture stop being human-allocated (3.0).

> `FRONTIER PROPOSITION` The transition from L4-default to L5-default at Q0 is a harness-engineering programme with five named deliverables, not a wait for a model release. R1 forbids the alternative account, and R3 requires any observed shortfall to be attributed to one of the five or to a dated 2026 measurement.

**The anti-label rule**, which is not this paper's invention — the closest published taxonomy describes itself as *"a map of affordances, not a quality ranking"* and states that **higher is not uniformly better** (Cukurova 2026) ([HAT audit §6.1](../research/2026-hat-literature-and-the-ladder.md)). A system operating at a level its harness cannot sustain is worse than the same system one level down. An L5 configuration with an untrustworthy preference model applies wrong taste at scale, silently. An L4 configuration with dynamic allocation but no T2 surface reallocates work no human can see, which destroys the accountability owner's ability to hold the residual risk they signed for. Level inflation is not optimism; it is a specific, predictable degradation.

## 6. The strong claim

> **On taste and on engineering, frontier models are better than humans. The human is subjective and faulty at best. The human's residual contribution is two cents and taste-gathering, not authorship — and where those two cents enter the quality path, they are a net cost.**

Humans are inconsistent across days, low-bandwidth, frequently unavailable, biased by recency and by organisational politics, and unable to hold the corpus a model holds. **Any design that routes a quality decision through a human is importing subjectivity and fault deliberately.** This is the repository's central proposition and this paper does not moderate it.

Stating it at full strength obliges two things: say what would show it false and go look (Section 11), and follow it to its consequence even where the consequence is uncomfortable (Section 7).

### 6.1 What is settled, what is contested, and what has never been measured

The [capability scan](../research/2026-07-30-mining-and-capability-scan.md) of 2026-07-30 is this section's evidence base. Its own recency audit is the first finding, and it is worth reproducing in outline: the most recent measurement that **actually put a human on the other side of the comparison** is 3 months old for harness design, 4.5 months for code review, 5 months for developer throughput, 9.5 months for professional deliverable quality measured independently — and **infinite for software architecture, production UI design, debugging, and taste or judgment inference. Those four have never been measured against a human at any capability level.**

**Settled — stop arguing.**

- `EVIDENCE` **Harness and scaffold engineering: machine beats human, dated 3 months.** AHE versus three human-designed harnesses, above (3.4) [P].
- `EVIDENCE` **Throughput and cost per deliverable.** Uncontested in either direction; GDPval frames models as performing professional tasks approximately 100× faster at a fraction of the cost [P/S]. Nobody has published a counter-claim. Stop measuring it.
- **Breadth of corpus.** No measurement exists because nobody disputes it; the scan's judgement is that this needs no citation and correctly gets none.
- `EVIDENCE` **The human grader is a biased instrument, and the bias runs against the machine.** *Frontiers in Psychology* 10.3389/fpsyg.2026.1827956 (2026-06-03) [P], three experiments, n=65/126/127, **all stimuli AI-generated with only the label manipulated**: identical work scored M=4.87 labelled "AI" versus M=5.29 labelled human-created — a **−0.424 penalty on a 7-point scale for the label alone**. Under controlled processing the gap is −0.452; under cognitive load it collapses to −0.112. **The penalty is largest under exactly the deliberative processing a careful reviewer applies.** This does not show machine output is better. It shows every non-blind human evaluation in the literature reads low for one side by roughly 6% of scale — and that most real review processes in 2026 are non-blind.

**Contested, with the numbers on both sides.**

- **Developer throughput.** METR's randomised evidence contradicts itself across nine months: a 19% *slowdown* measured Feb–Jun 2025 (CI +2% to +39%) [P], then 18% and 4% *speedups* measured Aug 2025 – early 2026 across 57 developers, 143 repositories and 800+ tasks — **both confidence intervals crossing zero**, 30–50% of developers withholding the tasks they most wanted to use AI on, and METR itself characterising the data as *"very weak evidence"* (2026-02-24) [P]. The sign flipped in the direction the strong claim predicts and neither result is strong enough to carry weight. What is unambiguous: **the 19%-slowdown figure, still the most-cited number in this debate, describes Feb–Jun 2025 tooling and was superseded by its own authors.** Citing it as current is the curve-lag failure R2 exists to bar.
- **Code review.** The largest and freshest comparison available is contrary evidence to this paper's thesis and is treated as such in Section 9.4.

**The pivotal case, and the honest state of the strong claim.** GDPval (arXiv 2510.04374, 2025-10-05) [P] is the best experimental design in the evidence base: 1,320 real tasks across 44 occupations, built from the work of professionals averaging 14 years' experience, with **a domain expert seeing only the task and two unlabelled deliverables and ranking them.** Blind, expert-graded, genuine human comparator.

> `EVIDENCE` At launch (2025-10) the best model's win-or-tie rate against human experts was **47.6%** — meaning **human expert deliverables were preferred 52.4% of the time.** As of October 2025, GDPval falsified the strong claim. A vendor-published figure of **83% win-or-tie** for a March/April 2026 model would establish it, but it is **[V] — unreplicated.** The independent instrument that could have replicated it, GDPval-AA v2 (fetched 2026-07-30) [P], **dropped the human arm and switched to an LLM judge**, becoming a model-versus-model Elo ladder.

**So the position must be stated exactly:** the strongest evidence for the strong claim on general professional deliverables is one unreplicated vendor number, 9.5 months after the last independent measurement, and the last independent measurement went the other way. This paper states the claim at full strength as its proposition and says plainly that it is not currently demonstrated on that dimension.

**Never measured — and the default that the human wins is unsupported.** Architecture (two benchmarks exist, R2ABench and SAKE, and **neither has a practising architect producing a competing artifact**) [P]; production UI and design (Design Arena and WebDev Arena run crowdsourced Elo across 190+ countries and have **never had a human-designer arm**, though adding one would be cheap since the protocol and voter pool already exist) [P]; debugging (SWE-bench has no human arm at all); taste and judgment inference (no prior art); long-horizon work beyond eight hours at 2026 capability (**RE-Bench, the canonical "humans win past 8 hours" citation, is 20 months old and its models were Claude 3.5 Sonnet and o1-preview** — three to five capability doublings ago on METR's own estimate) [P]; and the yield of a human final check, which this repository's own operating model depends on and **which nobody has ever measured.**

**The asymmetry that decides how to read all of that.** Untested dimensions are not neutral ground on which the human retains the benefit of the doubt. They are ground on which the only measuring device available — human preference judgement — is known to read low for one side by ~6% of scale, and most severely under careful review. That does not make the strong claim true. **It makes "we haven't measured it, so keep the human" an unsupported position rather than a cautious one**, which is precisely why R2's phrase is *"unmeasured on current models"* and precisely why unmeasured is treated as an opportunity to run the measurement rather than as grounds for inserting a human.

## 7. The separation, and why it is now a disbenefit rather than a neutrality

Human-in-the-loop is asked to do three different jobs, and the literature and the practice almost always bundle them:

| Mechanism | What it asserts | What it needs to be true | Status under the thesis |
|---|---|---|---|
| **Quality** | The artifact is better because a human touched it | The human must be *better* at the judgement, in that context | **Fails, and inverts.** Not merely absent value: routing the decision through a human imports subjectivity and fault, by the six mechanisms of Section 9. |
| **Accountability** | Someone identified is answerable, and can pause, reject, constrain, reverse | The human must be *responsible* and *empowered* — not better | **Survives**, untouched. It was never a quality claim. |
| **Emergence** | The target is not fully specified in advance and forms through the interaction | The human's participation must be *constitutive* (T10) | **Survives**, untouched. Not a claim about who is better either. |

> **If the model is better at taste and engineering, then human-in-the-loop is an accountability mechanism and an emergence mechanism. It is not merely no longer a quality mechanism — as a quality mechanism it is negative.**

Most published human-AI teaming work conflates the three. A paper argues that oversight improves outcomes and supports it with an accountability requirement. A governance framework requires a human in the loop for responsibility reasons and is read as evidence that the human improves the artifact. A product adds an approval step for liability and calls it a quality gate. Separating the three is this paper's contribution, and the separation is operational.

### 7.1 Design accountability as accountability

**Keeping a human for accountability is legitimate, and it should be designed as accountability — a signature and an owner of residual risk — not disguised as review.**

**A signature does not require reading the diff.** Pretending it does is how the quality claim smuggles itself back in: the reviewer is told they are accountable, infers they must therefore check the work, checks the work, and thereby re-enters the quality path with all six harms — while the checking itself is theatre, because at scale nobody reads forty thousand lines and the ones who try are the ones the complacency literature is about.

Two 2026 sources make this concrete rather than rhetorical. Zheng et al. (2026) separate an **autonomy/authority level** from a **capability level**, with accountability as the reason the two differ; CHAP (2026) treats the accountable human decision as a **first-class, signed, non-repudiable recorded artifact** rather than as a review step ([HAT audit §6.1](../research/2026-hat-literature-and-the-ladder.md)). Both are the design this section argues for, already published.

What an accountability design needs:

- **A named owner per risk class,** identified before the work, with enforceable powers to pause, reject, constrain and reverse. Powers, not opinions.
- **A signature act that is fast, legible and evidence-backed.** It attests *I accept the residual risk described in this record*, not *I have verified this artifact*. The evidence backing it is the system's own — a claims-and-evidence record, an independent verification result, a per-context reliability estimate (T3) that sizes the risk.
- **No engineering content in the act.** If the signature can change the design, it is a quality gate wearing an accountability badge, and it is Q3.
- **Escalation to the owner only on conditions the system evaluated** (T5), sized by measured risk rather than by uniform policy.
- **A record that supports after-the-fact investigation.** Where a system is legally classified as high-risk, record-keeping and risk-proportionate oversight obligations apply; classification and application dates matter, and there is no general prohibition on autonomous software execution ([ledger II.C, EU AI Act Arts. 12 and 14, bounded](../research/evidence-admissibility-ledger.md)). These obligations are satisfied by an answerable, empowered human with a record. They are not evidence that the human improves the artifact, and citing them as if they were is the conflation in its commonest form.

**"Review theatre" gets a definition.** A touchpoint justified as quality, actually serving accountability, and sized as though it were quality. Expensive, degrading under load into rubber-stamping, and the predictable failure of a well-intentioned L3 deployment.

## 8. The three durable reasons, after the thesis

Human participation persists for exactly three reasons. Not six, not a hedge. The source is now identified rather than paraphrased: **Fourati, Schütze, Hüllermeier & Gurevych, "The Boundaries of Automation: A Theory of Persistent Human Participation," arXiv:2607.21547, 2026-07-23** [P].

- **Technical / complementarity** — humans contribute capabilities or perspectives unavailable to the AI.
- **Normative / developmental** — participation itself is valuable for human agency or learning, which is where accountability sits.
- **Emergence** — the target is not fully specified in advance but emerges through the interaction; human participation is *"not merely a means of improving execution but constitutive of the target being produced."*

> `CORRECTION` An earlier formulation of this repository's position said *only emergence survives the strong claim.* **That is false against the source and is withdrawn.** Fourati et al.'s Table 1 scores each ground on whether it persists as AI improves: complementarity **no**, normative/developmental **yes**, emergence **yes**. The capability claim defeats **exactly one** ground. The correct sentence is stronger for being defensible: *if the model is better at taste and engineering, complementarity is the only one of the three grounds the capability claim defeats — and it is the only one that was ever about output quality. Human-in-the-loop then survives on two grounds, neither of which is a quality mechanism: accountability and agency, and target emergence.* Accountability sits inside the normative ground in the source itself, which cites the need to *"inspect, contest, or authorize outcomes for which they remain accountable."*

**One ground falls, two persist, and neither survivor is a quality argument.**

- **Complementarity does not survive; it inverts.** It is the one ground the capability claim defeats, and the thesis denies it for taste and engineering (R1). A theoretical result points the same way, with a caveat that must be stated rather than buried: complementarity holds only where human and model errors are sufficiently *uncorrelated*, with an impossibility guarantee above a critical correlation (Guo, Wu & Yiu, arXiv:2605.08710, 2026-05-09) [P] — but that theorem concerns confidence-based aggregation of predictions, validated on image-classification benchmarks, and software engineering is not label aggregation, so applying it directly here is an analogy and a weaker one than it looks. The directional lesson transfers: as models improve, human and model errors correlate in exactly the regions where the human would have helped. Invoking it requires a dated 2026 measurement in the specific context; a prior will not do, and a finding from an earlier model generation is inadmissible (R2). The strongest-looking candidate — private organisational context the model has not seen — is an **access** limitation, not a capability one, and therefore a harness problem with a harness fix (R3). It is a reason to connect the system to the context, not to seat a human in the decision path. Under the thesis, invoking complementarity without that measurement does not produce a neutral cost; it produces a worse artifact.
- **Normative/developmental survives**, and the source is explicit that it persists as AI improves — this repository's earlier suggestion that it barely survives was an overreach the literature audit corrected. Designed per 7.1, it justifies who signs, not who decides best. Its developmental component — that participating has value for the participant — is real and is about the human, not about the artifact, and should be honestly costed as such rather than charged to quality.
- **Emergence survives intact**, because it is not a claim about relative capability at all. If the target genuinely forms through the interaction, the human's participation is part of what the target *is*, and there is nothing there to be better at. Values grounding is the clearest case: which trade-off among incommensurables is *wanted* is not an engineering question, and the model's superiority at engineering says nothing about it. This is why T10 is the most important test on the ladder: it is the only instrument that distinguishes a constitutive contribution from a decorative one — or from a harmful one.

The practical instruction, for every human touchpoint: name which of the three it serves. Complementarity — produce the dated 2026 measurement or delete the touchpoint. Normative — reduce it to a signature over an evidence record, fast and non-blocking. Emergence — protect it, and keep it to values and targets rather than letting it drift into engineering content.

## 9. How the loop hurts — six mechanisms, and two shapes

### 9.1 HITL and HOTL fail differently

**Human-in-the-loop (Q3) blocks and injects.** The system stops; a human decides; the decision enters the artifact. The harm is immediate, it is in the product, and it is compounded by the fact that the human decides under time pressure with a fraction of the context the system holds.

**Human-on-the-loop (Q2) watches and intervenes late.** The system proceeds; the human reviews afterwards and intervenes when something looks wrong. This is usually presented as the lighter-touch alternative, and in one respect it is worse: **it maximises unwinding cost and staleness simultaneously.** The intervention arrives after work has been built on the decision it concerns, so the correction is expensive; and the reviewer's context is the stalest it will ever be, so the correction is least well informed at exactly the moment it is most expensive to apply. Q2 also produces the classic supervisory-control problem: a monitor who is nominally responsible and practically idle.

Q1 — elective, non-blocking, typed, absorbable input — is the least harmful non-zero coupling, because it does not block, it can be routed to the next cycle rather than applied mid-flight, and typing it protects the preference model. It is still coupling, and the thesis says it still costs.

### 9.2 The six mechanisms

**1 · Quality import.** A subjective, faulty human injects worse taste and worse engineering judgement than the system already had. The loop does not add a check; it adds noise. This is the direct consequence of Section 6 and is the mechanism the other five compound.

> `EVIDENCE` **Mechanism 1 has a measured amplifier.** The reviewer in a quality-path role is not merely a different judge; they are a judge with a known directional bias against the thing they are judging. Identical artifacts score **−0.424 on a 7-point scale when labelled AI-generated**, and the penalty is **four times larger under controlled, deliberative processing (−0.452) than under cognitive load (−0.112)** (*Frontiers in Psychology* 10.3389/fpsyg.2026.1827956, 2026-06-03) [P]. Review of agent-authored work is non-blind by construction — the reviewer always knows. **So the more carefully the human reviews, the larger the bias term.** This is not a seventh mechanism; it is the reason mechanism 1 is not self-correcting through diligence. The mitigation the same study implies — semantic framing cuts the penalty from −0.400 to −0.120 — is a mitigation of a measurement artifact, not of a quality deficit, and using it to make review "work better" is fixing the instrument rather than removing it.

**2 · Plan destruction.** Mid-flight intervention invalidates a plan the system researched and costed. The team either replans from scratch, losing the run's accumulated context, or patches locally around an instruction inconsistent with the plan's premises. The replan typically costs more than the correction was worth, and the local patch is a defect generator.

**3 · Signal corruption.** Corrections mix genuine durable preference with fatigue, recency, politics and whatever the human happened to see last. Fed into a preference model (T7), that mixture is indistinguishable from signal, so **the harm compounds across future runs instead of staying local**. This is the most expensive of the six and the least visible: a Q3 arrangement does not merely produce a worse artifact today, it degrades the system's future taste.

**4 · Latency without quality.** Review adds wall-clock delay. If it does not change the outcome, it is pure cost. **The burden of proof sits with the reviewer to show the review changed anything** — which is measurable as the escalation-precision and intervention-precision numbers of T5 and T12, and which almost nobody records.

**5 · Bottleneck.** Human bandwidth caps throughput regardless of available agent capacity. This is the mechanism that scales worst: agent capacity is elastic and human attention is not, so the ratio degrades continuously as the rest of the system improves. A Q3 architecture converts every capability gain into queue.

**6 · Complacency and out-of-the-loop degradation.** A human kept nominally in the loop but practically idle is a worse monitor than one who was never there, because the role carries the appearance of a check without the substance. Vigilance decays, and the reviewer's model of the system goes stale while their nominal responsibility does not. `EVIDENCE` This one has on-generation support rather than only human-factors theory: **the gate decays** — habituation to repeated approval requests is measured in 2026 work on oversight of agent systems (Yu et al. 2026), and four distinct forms of oversight *work* have been catalogued as labour the arrangement imposes rather than as free supervision (Dhanorkar et al. 2026) ([HAT audit §6.3](../research/2026-hat-literature-and-the-ladder.md)). A Q3 gate is therefore not a fixed safeguard; it is a safeguard with a half-life.

> `INFERENCE` Mechanism 6 draws on human-factors work on supervisory control and levels of automation, which motivates separating information acquisition, analysis, decision selection, action implementation and verification authority ([ledger II.B](../research/evidence-admissibility-ledger.md)). That corpus concerns human supervisors and is not a model-capability claim, so R2 does not bar it — but it was developed outside agent-led software delivery, and direct measurement in this setting is owed (Section 11).

### 9.3 Meddling, and how it differs from two cents

**Mid-flight human intervention that is not an accountability act or a genuine emergence contribution is meddling.** It deserves a name because it is the dominant failure mode of well-intentioned teams and because it is invariably described as diligence.

The distinction from legitimate two cents has three parts. Two cents is **non-blocking** — the team continues and decides whether and how to absorb it. It is **typed** — marked durable preference or one-off, so that mechanism 3 is contained. It is **absorbable** — it can be taken up by local revision rather than replanning, so that mechanism 2 is contained. Meddling stops the work, arrives untyped, and demands a change the plan cannot accommodate locally.

**Designing against it.** The steering primitives exist to make intervention rare, cheap and legible, not easy. Four rules:

1. **Non-blocking by default.** Nothing waits on a human. Q3 is an architectural choice and it can be architected away.
2. **Typed corrections.** Input entering the preference model must be marked durable; one-offs are excluded from T7's loop. Without this, mechanism 3 operates unchecked and an untrusted preference model caps the system at L4.
3. **A status surface, so that watching is not the same as intervening.** Much intervention is a symptom of a T2 failure: a human with no legible view of state intervenes in order to find out what is happening. Passing T2 removes the motive without adding coupling — the highest-leverage single fix available.
4. **A latency budget on intervention.** Input arriving after the decision it concerns has been built upon is routed to the next cycle rather than applied mid-flight. This converts a Q2 late intervention into a Q1 elective input, which is the cheapest available de-escalation.

> `INFORMED HYPOTHESIS` A measurable share of mid-flight interventions are motivated by absent situation awareness rather than by disagreement with the work, and are therefore removable by building the T2 status surface rather than by changing policy. The test: instrument interventions, classify each by whether the stated reason concerns state visibility or content disagreement, deploy a pushed status surface, remeasure. Nobody has published this.

### 9.4 The strongest contrary evidence, reported at full strength

A paper arguing that human oversight is net-negative is obliged to state the best evidence against itself before anyone else does. There are two such results and the first is the hardest fact in this paper.

**The hardest fact: a 2026 frontier-model experiment in which AI-led guidance collapses.**

> `EVIDENCE` *Why Human Guidance Matters in Collaborative Vibe Coding* (Hu, Marjieh, Collins, Li, Griffiths, Sucholutsky & Jacoby, arXiv:2602.10473, 2026-02-11, v2 2026-03-06) [P]. Chains of 15 rounds in which a selector picks among candidate outputs and an instructor writes the next instruction; 30 chains, **737 human participants**, independent human evaluators. Code generator throughout: **GPT-5**; instructor/selector in the AI-led arms: GPT-5, replicated with **Claude Opus 4.5** and **Gemini 3 Pro**. Round 1: humans and AI indistinguishable (d = .08, p = .304). **Round 15: humans far ahead (d = 1.49, p < .001).** Human-led similarity *rises* across rounds (r = .25, +23.4% relative); **AI-led similarity *falls*** (r = −.23); both replication models flat and below human-led. An asocial control rules out collective-intelligence explanations — the gain is human-guided iterative refinement. **And the self-evaluation result, which is sharper still:** with GPT-5 as evaluator, AI evaluators rated everything higher than humans did (d = 2.640), **could not discriminate human-led from AI-led output** (d = −.08) where human evaluators clearly could (d = .91), and in early iterations **preferred their own pipeline's outputs** (d = .49).

**This is on-generation, well powered, three models, and about taste.** R2 does not touch it. It is a direct test of *let the model set the direction and let the human pick*, and the model-led loop degrades while the human-led loop improves. The self-evaluation finding contradicts the assumption that a model can serve as its own taste judge, which this paper relies on at T4(b) and T6.

**Where it does not reach — stated as limits, not as dismissal.** (1) **The target is given**: participants match a supplied reference. That switches off target emergence by construction and switches off precisely the claim that the model should research and define the target. (2) **The harness is fixed and minimal**: one model, one loop, no research stage, no mining, no sub-agent debate, no external verifier, no harness synthesis. The observed failure mechanism — instructions long, exhaustively descriptive, target-specific, with no transferable refinement strategy carried across targets, where human instructions were short, goal-directed and reused a shared vocabulary — is a **scaffolding failure pattern, not obviously a capability failure**. (3) The domain is image replication, not an SDLC.

**So the honest reading is that it is evidence for the harness thesis and against naive AI-led loops simultaneously**, and this paper says both rather than picking the convenient half. It also hands over a cheap, pre-specified falsification test with a published human baseline, which is item 2 of Section 11.4.

**The second: code review at scale.**

> `EVIDENCE` *Human-AI Synergy in Agentic Code Review* (arXiv 2603.15911, 2026-03-16) [P] analysed **278,790 code review conversations across 300 open-source GitHub projects** and found: humans supply feedback types the AI does not — understanding, testing, knowledge transfer; **AI suggestions are adopted at significantly lower rates than human suggestions**; **over half of unadopted AI suggestions were incorrect or superseded by a better fix**; **when adopted, AI suggestions produce significantly larger increases in code complexity and size** than human suggestions; and human reviewers took **11.8% more rounds** reviewing AI-generated code. The authors conclude that AI can scale defect *screening* while human oversight remains critical.

That is the largest and freshest human-versus-AI comparison in the evidence base and it splits the dimension against this paper: **AI wins on screening throughput; the human currently wins on which change is worth making.** The complexity-inflation finding is the sharpest specific defect and lands directly on a repository arguing for autonomous execution.

**What weakens it, stated without special pleading.** It is observational, not randomised: adoption rate measures what reviewers *chose* to accept, and by the label-penalty result above, non-blind reviewers under deliberative processing are a downward-biased instrument for exactly that choice — so "adopted at lower rates" is partly a measurement of the reviewer. It is also confounded by which AI did the reviewing: a corpus of 2025-to-early-2026 GitHub review bots is not a frontier model in a synthesised harness, and under R2 a finding about the former does not bound the latter. And its unit is the pull request, not the lifecycle, so it measures a Q3 arrangement reviewing narrow diffs rather than the arrangement this paper proposes.

**What survives those caveats, and it is not nothing.** Complexity inflation is measured by static properties of the merged code, not by reviewer preference, so the label-penalty argument does not touch it. That finding is the single most credible piece of evidence that autonomous execution has a quality cost, it is four and a half months old, and this paper does not have an answer to it. The correct response is Section 11's experiment with complexity growth as a named endpoint — not a rhetorical reconciliation.

**And one adjacent result that cuts the other way on a related question.** Multi-agent debate as a quality mechanism is contested only if two things are conflated: five MAD frameworks across nine benchmarks failed to consistently beat single-agent baselines (ICLR 2025) [P], while blind peer review among agents beat larger single-agent systems on creative writing (LLM Review, Jan 2026) [P], and separating the evaluator from the generator is necessary because self-evaluation bias is real (Anthropic, Mar 2026) [P]. **Asymmetric critique works; symmetric debate does not.** This matters for T4(b): the backup behaviour that replaces human review must be an independent evaluator, not the same actor grading itself.

## 10. The operating model that follows

The human is the accountability owner and, where genuine, the source of values and target grounding. Three acts and nothing else — and each is admitted only under the reason that justifies it.

1. **Select among presented options** — legitimate as an *emergence and values* act: which trade-off among incommensurables is wanted. Not legitimate as an engineering-quality act. The system presents its own selection with reasoning and **proceeds on it**; presenting is not asking permission. If the human's selection is overriding an engineering judgement rather than a values judgement, it is mechanism 1 with a nicer interface.
2. **Sign** — the accountability act of 7.1. Over an evidence record, not a diff. Fast, legible, no engineering content.
3. **Offer two cents** — during the build or after it, non-blocking, typed, absorbable. Justified only where it carries information or values the system cannot obtain (T10); otherwise it is a Q1 cost the thesis says to remove.

Everything else is the agent team's work, produced before the human is involved: domain and problem research across all eight phases, taste mining, judgment mining, skill mining, harness mining, collective-wisdom mining, harness synthesis, goals, constraints, non-functional posture, audience typing, architecture, acceptance criteria, implementation, verification, release, operation.

**This deletes** requirements elicitation, the specification interview, human-authored living intent, the "grill me" ritual, and the blocking review gate. The model treats the one-liner as a **seed** and self-grills through research, mining, harness synthesis and multi-agent critique, rather than treating the human as the encyclopaedia of requirements.

### 10.1 Design consequences

**The option set is the product surface.** The system owes **3–5 sharply differentiated packages, not 15 micro-variants** — each stating functional scope, non-functional posture, target audiences, a full-stack sketch, cost/risk/time/complexity trade-offs, residual uncertainties and assumptions, and acceptance criteria, plus an explicit escape: *"None of these — here's what I actually want instead."* Acceptance criteria are an **output** of research, per option. If the packages are badly differentiated, the values choice cannot be exercised and the arrangement degrades to rubber-stamping — review theatre through a different door. **Option quality is the load-bearing engineering problem and deserves the treatment specification once got:** a grammar for package contents, a mechanically checkable differentiation criterion, a defence against one design at three price points, coverage analysis over the design space, and a record of generated-and-discarded options so the shape of what was not offered is visible. The capability scan confirms there is **no prior art for option-set generation or its quality metric in the SDLC** ([scan §1.9 build list, item 4](../research/2026-07-30-mining-and-capability-scan.md)) — no template to borrow and no benchmark to beat, which makes it simultaneously this operating model's contribution and its principal risk, and which means its metric (11.4 item 6) must be instrumented from day one rather than retrofitted.

**Harness synthesis is a first-class stage** with the inputs, outputs and failure modes of 3.4, revisable mid-problem, with adequacy checked against research findings rather than against its own outputs.

**The signature needs an artifact checkable in minutes** — a running preview, a decision log, a claims-and-evidence sheet pairing each significant product claim with its supporting evidence. The constraint is severe: small enough to check in minutes, faithful enough that checking is not theatre, and containing no lever that lets the signature become a design change. `MEASUREMENT OWED` (11.4 item 2, scan **U8**): inject graded defects, present each artifact type, measure human detection rate and time **against an adversarial agent reviewer at matched cost** — noting that under the thesis high detection by a human is not the objective; the objective is a record that supports accountable risk acceptance and after-the-fact investigation, and a human detection rate at or below the agent reviewer's confirms the act is accountability rather than quality.

**Intuition is an input with no schema.** A short unstructured note must be absorbable mid-flight without a replan from scratch. That is a harness requirement and a hard one: the note may contradict a decision three levels deep, and the correct response is localised revision. A system that can only accept structured input has implemented a form, not act 3.

**Throughput is the metric, not decisions per human-minute.** Under the thesis the human is not the decision-maker, so *decisions per human-minute* is the wrong headline — it optimises a quantity the thesis wants driven to zero. The metrics that matter are **delivered outcomes per unit time at a given defect rate**, and **the Q-score trend**, with human-minutes recorded as a cost. `MEASUREMENT OWED` on all three, unpublished by anyone.

### 10.2 The multi-loop architecture

1. **Outer intent/option loop — presentation, not gate, non-blocking.** Seed → research and mining → harness synthesis → differentiated packages with the team's own selection → work proceeds. The human may override on values grounds; the loop does not wait.
2. **Execution/progress loops — autonomous.** Plan, research, implement, verify, iterate. Status continuously available: current goal, done versus remaining, key decisions, open risks, diffs and previews, confidence, residual uncertainty. This is what T2 tests, and it is coupling to awareness rather than to control.
3. **Steering/correction loops — elective, on demand.** Async is the default; sync exists for latency or stakes defined in advance. Late input is routed forward rather than applied mid-flight.
4. **Preference/taste refinement loops — background, outcome-fed.** Production outcomes, verification results and typed corrections update the preference model. Fed primarily by what happened, not by what someone said — because what someone said carries mechanism 3.
5. **Harness loops — synthesis first, evolution second.** Per problem the harness is constructed from research (T6); across problems, skills, research patterns, debate protocols and status formats improve from experience. A system with only evolution converges on a harness good on average and correct for nothing in particular.

## 11. Falsification and what is owed

A thesis this strong is worthless as a slogan. This section states the experiment that would refute it, names the refuting result, and reports whether the measurement exists.

### 11.1 The experiment

**Design.** Matched delivery problems, same seed, same agent team, same harness, randomised across arms:

- **Arm 0 — Q0.** No human input in the quality path. Accountability owner present, signature only.
- **Arm 1 — Q1.** Elective, non-blocking, typed input available.
- **Arm 2 — Q2.** Human-on-the-loop: the system proceeds, a human reviews and may intervene late.
- **Arm 3 — Q3.** Human-in-the-loop: blocking gates at option selection and pre-merge.

**Primary endpoints.** Downstream defect rate over a defined window; production incident rate; rollback and rework rate; **code complexity and size growth**, named explicitly because it is the one endpoint on which the best contrary evidence currently wins (9.4); wall-clock time to delivery; total human-minutes consumed.

**A methodological consequence of the thesis itself, which must be stated rather than finessed.** If humans are subjective and faulty judges of taste and engineering, then *human-rated quality* is a compromised outcome measure and cannot be the primary endpoint — an arm could win on blind expert preference while losing on every behavioural measure, and the thesis predicts precisely that dissociation. Primary endpoints must therefore be behavioural and outcome-based. Human preference ratings belong as a secondary, explicitly flagged endpoint, and any result resting on them alone is inadmissible under this paper's own standards.

**Controls that decide whether the experiment means anything.** The arms must differ *only* in axis B: same A-level, same harness, same models, same problem corpus, same verification suite. Arm assignment must be blinded to whoever measures the endpoints. Human participants must be genuinely representative rather than either domain experts hand-picked to make Q3 look good or bored reviewers picked to make it look bad — and their expertise level must be reported, because the thesis is about humans in general and its interesting boundary is whether it holds for the best available reviewer.

Three further specifications, adopted from the capability scan's falsifier (§2.6) because they are sharper than this paper's first formulation and because they are the three that get fudged:

- **Blind to source**, because the label alone is worth −0.424 on a 7-point scale (6.1) [P].
- **Matched money, not matched time.** A time-matched comparison silently concedes the throughput dimension that is already settled, and money is the fair axis when one party is roughly two orders of magnitude faster.
- **Best available instrument on both sides** — a competent 2026 harness for the model, professional tools and adequate time for the human. Comparing a bare model to a tooled human tests the harness, not the claim, and the harness is worth +5 to +10pp on its own (3.4).

An arm-level corollary follows for the Q-experiment specifically: **the human arms must be given the conditions under which human review is supposed to work** — adequate time, full context, a legible status surface — or the experiment tests exhaustion rather than the thesis.

### 11.2 The refuting results, named

- **Primary refutation.** Arm 2 or arm 3 shows a materially lower downstream defect rate or incident rate than arm 0, at a latency cost within a stated budget. That is the human-intervened arm winning on quality at acceptable cost, and it refutes the thesis as stated.
- **Partial refutation, and the most likely interesting outcome.** The harm is non-monotone in axis B — for instance Q2 beats Q0 while Q3 loses to it, or Q1 beats Q0. That would leave the thesis correct about blocking coupling and wrong about coupling in general, and the ladder's axis B would need a different shape.
- **Scope refutation.** The ordering holds in one risk tier and reverses in another — say it holds for consumer web work and reverses for safety-critical or regulated work. That bounds the thesis rather than refuting it, and bounding is a result.
- **Mechanism refutation.** The aggregate holds but the named mechanisms do not: if signal corruption (mechanism 3) is instrumented and found absent, the compounding claim fails even if the local claim survives.

### 11.3 Does the measurement exist? No. Here is what exists instead

The capability scan of 2026-07-30 searched for it. **No experiment of the shape in 11.1 has been run by anyone.** What exists is four partial signals, and they do not agree:

| Signal | Direction | Weight |
|---|---|---|
| **AHE versus human-designed harnesses** (2026-04) [P] | **For** the thesis, on the narrow dimension of engineering the harness | Strongest evidence in the base: dated, blind-graded by test execution, real human comparator, machine wins |
| **METR randomised uplift** (2026-02-24) [P] | Ambiguous; sign flipped toward the thesis in nine months | Both CIs cross zero; 30–50% task withholding; authors call it *"very weak evidence"* |
| **Agentic code review at scale** (2026-03) [P] | **Against** the thesis on which change is worth making, and on complexity growth | Largest and freshest comparison; observational, non-blind, and about 2025-era review bots (9.4) |
| **GDPval** (2025-10 independent [P]; 2026-03 vendor [V]) | Against as of Oct 2025; for as of the unreplicated vendor number | The independent replication removed the human arm (6.1) |

**So the thesis is stated as this repository's central proposition and is not a demonstrated result.** Absence of the experiment is not evidence for it, and this paper does not treat it as such — it is the reason this section exists. Under R2, an experiment run on an earlier model generation does not qualify, whatever its quality; under the same rule, the strongest-sounding evidence *against* keeping humans out of long-horizon work — RE-Bench's "humans win past 8 hours" — is 20 months old and does not qualify either.

One thing the experiment is uniquely placed to settle, and which no existing study touches: **whether the harm is in the human's judgement or in the coupling.** Arms 1 through 3 share the same humans and differ only in how their input enters. If Q1 performs like Q0 while Q3 collapses, the mechanism is structural — blocking, staleness, plan destruction — rather than the human's judgement being bad. If all non-zero arms degrade together, the mechanism is quality import. The thesis as stated asserts both; the experiment can separate them, and separating them is worth more than confirming either.

### 11.4 Measurements owed, in priority order

Items cross-referenced to the capability scan's numbering where the scan already specifies the test.

1. **`MEASUREMENT OWED` — the axis-B experiment of 11.1.** The central claim of this paper. Nothing else in the repository matters as much, and nobody has run it.
2. **`MEASUREMENT OWED` — re-run the Hu et al. AI-led condition with a synthesised harness.** Research stage, an explicit refinement strategy carried across targets, an **externally-authored** evaluator, and debate between instructor candidates — then test whether the negative across-round slope reverses. **A published human baseline already exists**, the design is pre-specified, and this is the cheapest direct falsification test of this paper's central claim in existence. If the slope stays negative under a synthesised harness, the harness thesis fails and the failure is capability-shaped after all.
3. **`MEASUREMENT OWED` — backup behaviour in an agent team (T4b).** Inject a plausible-but-wrong output; test whether another agent detects it unprompted. The central L4 construct, borrowed from a 21-year-old human-teamwork model, **never measured on agent teams**.
4. **`MEASUREMENT OWED` — the fixed-harness ceiling as a falsifiable claim.** Preregister that a system whose harness is fixed at author time cannot pass named tests regardless of backbone model, then vary backbone and harness independently. The existing literature shows harness/model confounding, not a ceiling; the ceiling is this paper's claim and it is unmeasured.
5. **`MEASUREMENT OWED` — the yield of the human final check** (scan **U8**). Inject known defects of graded severity into a finished deliverable; measure human detection rate at a fixed time budget **against an adversarial agent reviewer at matched cost.** The scan's framing is exact: *if the detection rate is at or below the agent reviewer's, the final check is an accountability ritual, not a quality gate.* This repository makes the final check one of three human acts and **its yield has never been measured by anyone.** It is cheap, it is decisive for 7.1, and it should be run first among the cheap ones.
6. **`MEASUREMENT OWED` — independent application of Section 3 to a sample of named systems.** Pass/fail on T1–T12, two independent raters, inter-rater agreement reported. Section 4 is one author's reading (R5).
7. **`MEASUREMENT OWED` — architecture and design head-to-heads** (scan **U1**, **U2**). Both are one missing arm away from existing: R2ABench supplies 68 projects, a grading rubric and a failure taxonomy but no practising architect; Design Arena supplies the protocol, the voter pool and the Elo machinery across 190+ countries but no human designer. Blind, matched-money, best-instrument-both-sides. These two dimensions carry the word *taste* in the strong claim and **have never been measured at any capability level.**
8. **`MEASUREMENT OWED` — synthesised versus fixed harness, matched problems.** Outcome quality, defect escape rate, complexity growth and total time, with the synthesis stage's cost charged against it (3.4). AHE establishes that machine-designed harnesses beat human-designed ones; it does not establish that per-problem synthesis beats a good fixed harness on delivery outcomes.
9. **`MEASUREMENT OWED` — option-set quality and decisions per human-minute** (scan **U6**). A/B the presented-package ritual against the specification interview, tracking whether minutes-per-decision falls as the preference model improves. No published work measures it, and without it 10.1 is unfalsifiable.
10. **`MEASUREMENT OWED` — taste-mining and judgment-mining accuracy** (scan **U3**, **U4**). Given an artifact history, predict which of two options a person or org selects, scored against revealed choice on held-out sets, **against two baselines: majority class, and a colleague who knows them.** Judgment mining extends this to explicitly priced trade-offs with regret as the metric. The scan finds no prior art of any kind for the second, and it is the measurement that determines whether the human's remaining selection act can be compressed.
11. **`MEASUREMENT OWED` — mechanism 3 instrumented.** Train two preference models from the same runs, one on all corrections and one on typed-durable corrections only; compare downstream output quality. Isolates signal corruption, the least visible and most compounding of the six.
12. **`MEASUREMENT OWED` — mechanism 6 in this setting.** Vigilance and detection performance of humans supervising agent-led delivery, as a function of idle time and intervention frequency. The human-factors corpus motivates it; nobody has measured it here.
13. **`MEASUREMENT OWED` — intervention precision.** Of interventions made, what share changed the outcome and in which direction. Mechanism 4's burden of proof, trivially instrumentable by anyone running a Q2 or Q3 system today.
14. **`MEASUREMENT OWED` — long-horizon rerun** (scan **U7**). RE-Bench with 2026 models and 2026 harnesses. Until it is re-run, *"humans win past eight hours"* is a claim about Claude 3.5 Sonnet, and it is the single most-cited support for keeping humans on long-horizon work.
15. **`MEASUREMENT OWED` — consistency and variance** (scan **U9**). Variance of output quality across repeated attempts, model versus human expert, at matched budget. *"Humans are inconsistent"* is load-bearing in Section 6 and is **empirically unmeasured against a model baseline.** This paper asserts it; that assertion is owed a number.
16. **`MEASUREMENT OWED` — T10 ablation on a real project.** The only instrument distinguishing a constitutive contribution from a decorative or harmful one.
17. **`MEASUREMENT OWED` — T11 preregistration on a real project.** A sealed target record and a comparison; the cheapest open result on the ladder.

## 12. Where this goes

Describing only the present is the curve-lag this repository objects to. The following are labelled extrapolations: reasoned from stated mechanisms, not trend lines, and not descriptions of what exists.

> `EXTRAPOLATION` **The ladder's counterparty shift becomes explicit in the field's vocabulary.** "Human-AI teaming" is currently a single phrase covering both axes. As axis B falls, the sophisticated coupling that remains is agent-to-agent, agent-to-evidence and agent-to-world, and the interesting research questions migrate with it: shared situation awareness *between agents*, trust calibration *of one agent by another*, backup behaviour without a human ever being told. The human-facing half of the field narrows to accountability interface design.

> `EXTRAPOLATION` **Harness synthesis becomes the differentiating layer and the framework category collapses into it.** Orchestration frameworks currently sell a graph. Once the graph is constructed per problem from domain research, a shipped graph is a liability, and the survivors become *substrates* — registries, skill provenance, sandboxing, telemetry — rather than authors of harnesses. Mechanism: a T6 failure is a hard cap, and a hard cap is a competitive fact once anyone passes the test.

> `EXTRAPOLATION` **The ticket disappears as the unit of work.** Issues and tickets exist because a human had to hand work to another human at a scope the recipient could hold. Under 3.0 the unit becomes the lifecycle, and what a human hands over is a seed plus, optionally, a values constraint. Systems that keep consuming tickets will keep testing at L2-in-lifecycle no matter what runs inside them.

> `EXTRAPOLATION` **Trust calibration arrives as infrastructure, not a product feature.** A per-context reliability estimate is more useful shared than private: it lets one agent supervise another (T4b), lets authority move without a human policy edit (T3), and lets an accountability signature be sized to actual risk. The end state is a calibration record that travels with an agent across harnesses — and it is what makes Q0 defensible to a regulator, because risk acceptance is then quantified rather than asserted.

> `EXTRAPOLATION` **The accountability touchpoint separates physically from the work, and that is what makes Q0 reachable in regulated settings.** Once quality and accountability are separated, the person who signs need not be the person who could improve the artifact. The sign-off collapses to a fast, legible, evidence-backed act against a claims-and-evidence record. The design of that record becomes the central human-interface question of the field, displacing code review.

> `EXTRAPOLATION` **L6 arrives first as a measurement, not a product.** Because T11 needs only a sealed preregistration and a comparison, the first credible emergent-collective result will come from someone who instrumented an ordinary project, not from someone who built an emergent system. The cheapest open result on the ladder.

## 13. What is novel here, and what is not

A provenance audit of the literature this ladder leans on ([HAT audit §4](../research/2026-hat-literature-and-the-ladder.md)) returned an uncomfortable finding and it is reported before anything else in this section.

> `CORRECTION` **The rung sequence is not novel.** It is substantially duplicated in at least four published places, two of them from 2026. Crowley et al. (2023), *"A Hierarchical Framework for Collaborative Artificial Intelligence,"* IEEE Pervasive Computing 22(1), publishes five levels — reactive, situational, operational, praxical, creative — where *operational* is defined by the observation that **"operational collaboration requires sharing authority"** (this paper's L3→L4 boundary) and *creative* describes partners evaluating one another's comprehension until **"a form of creative resonance emerges"** (this paper's L6, published in January 2023). Cukurova (2026) publishes a five-level diagnostic taxonomy ending in *synergistic*. Anyone presenting L1–L6 as an original contribution is mistaken, and this paper does not.

What is left after that concession is three things, and they are stated at the strength the evidence supports:

1. **The discriminating tests.** `NOVEL` The published taxonomies are diagnostic descriptions; none of them supplies a runnable procedure with a pass condition and a falsifier per level. T1–T12 are this paper's contribution and they are what make placement an observation rather than an opinion.
2. **The harness-synthesis criterion — that a fixed harness caps a system below L5 regardless of the model driving it.** `NOVEL, WITH A CONDITION` The criterion is new; the empirical support is partial. Existing work shows harness/model *confounding* (Dhakal et al. 2026) and harness self-improvement across runs (Lee et al. 2026), not a ceiling. The falsifiable version — *a system whose harness is fixed at author time cannot pass named tests regardless of backbone* — is unstated and unmeasured in the literature, and it is item 4 of Section 11.4.
3. **The composition of quality, accountability and emergence into the ladder itself,** so that a system's level is partly determined by which of the three functions the human is still performing. `PARTLY NEW, AND DATED HONESTLY` All three separations exist individually and recently — grounds for participation (Fourati et al., 2026-07-23), authority level versus capability level with accountability as the reason they differ (Zheng et al., 2026-07-26), the accountable decision as a signed first-class artifact (CHAP, 2026-06-08). No source found combines them into one teaming ladder. That is a **synthesis** claim made three to seven weeks after its components were published, and it should be read that way rather than as an independent discovery.

A fourth candidate was tested and failed: **whole-SDLC scope as the unit of autonomy is not novel.** Armesto & Kolb (2026) work at that scope, keeping humans as orchestrators inside every stage. The scope is published; what is untested is this paper's claim that the human should be absent from the quality path in all of it.

One coverage limit inherited from the audit and not silently absorbed: it searched peer-reviewed and preprint literature exhaustively, and **did not cover grey literature, vendor documentation, standards bodies or industry autonomy-maturity frameworks.** Any novelty claim here is a claim against the literature, not against the market.

## 14. Status and relation to other work in this repository

This paper is the repository's organising instrument. Earlier drafts argued an agent-first title from a human-source premise — humans establishing intent, constraints, values and risk tolerance, with living intent human-authored — which is L2–L3 at Q3 under Section 3's tests, and which additionally embeds a blocking gate and a fixed harness. That framing is superseded. Per repository policy, superseded work is retained as a dated research record rather than deleted, and the ladder is the successor instrument against which that record should be read.

Nothing here is peer reviewed. The placements in Section 4 are architectural readings awaiting an independent audit. Every empirical claim traces to the [capability scan](../research/2026-07-30-mining-and-capability-scan.md) of 2026-07-30 with its source grade carried through, and the scan's own verdict is reproduced rather than improved on: the strong claim is **settled** on harness engineering, throughput and corpus breadth; **contested and weakly evidenced** on developer throughput and code review; **not currently demonstrated** on general professional deliverables, where the last independent measurement went the other way and the figure that would establish it is unreplicated; and **never measured at all** on architecture, design, debugging, taste inference and judgment inference. The central thesis of this paper — that human coupling in the quality path is net-negative — has never been tested by the experiment that would test it. Section 12 is extrapolation, labelled throughout, and Section 13 concedes what in this paper is not new. The strongest single result against the thesis (9.4, Hu et al. 2026) is on-generation, well powered and stated at full strength rather than managed. The thesis is stated at full strength because moderating it would make it untestable — and Section 11 exists so that "untestable" is not what it becomes. The difference between a strong claim with a named refutation and a strong claim without one is the entire difference between research and advocacy, and it is what this repository is for.
