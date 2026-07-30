# Agent-First, Human-Second

**Status:** `WORKING DRAFT` — revision 3, net-negative thesis
**Review status:** Not peer reviewed; conceptual and evidence review in progress
**Draft date:** 2026-07-30
**Supersedes:** revision 1 (living intent as a human-authored object; human selection as a required gate; assistant-era findings used as live capability constraints) and revision 2 (human participation as *optional*, presented as a notification with override). Revision 2 was still too soft. The claim is not that the human is unnecessary. It is that **inserting one makes the output worse.** Prior positions are recorded rather than deleted, since this repository is a research record.
**Evidence map:** [`../research/claim-source-map-agent-first.md`](../research/claim-source-map-agent-first.md)
**Adversarial review:** [`../research/adversarial-review-notes.md`](../research/adversarial-review-notes.md)
**Capability scan:** [`../research/2026-07-30-mining-and-capability-scan.md`](../research/2026-07-30-mining-and-capability-scan.md) — **landed 2026-07-30**, and cited throughout §4 and §7. It settles fewer questions in this paper's favour than the paper would like, and §4.6 states the part that cuts against the thesis before §4.7 states the part that supports it.

## Abstract

This working paper states and tests a strong proposition: that Mythos-class frontier models are, as of July 2026, at general-intelligence level for software delivery work, and that consequently **human-in-the-loop and human-on-the-loop are net-negative for that work** — not merely unnecessary, but harmful. The correct unit of agent autonomy is the whole software development lifecycle rather than a phase inside it: the agent team performs domain and problem research across discovery, architecture, build, test, security, release, operations and evolution, and then solves. Three consequences are argued. First, *living intent stops being a human input*: goals, constraints, non-functional posture, audience typing, taste and acceptance criteria are **mined and derived** from domain research, comparable products, failure-mode corpora, regulatory patterns, prior outcomes and accept/reject/edit signals, then continuously revised against runtime evidence. Second, *human intervention is a defect channel*, and the paper names and separates six mechanisms by which it harms — quality import, plan destruction, signal corruption, latency without quality, bottleneck, and complacency-driven reviewer degradation — while distinguishing in-the-loop failure (blocking and injecting) from on-the-loop failure (intervening late, when unwinding costs most and context is stalest). Third, *accountability is not review*: keeping a human answerable for residual risk is legitimate and should be built as a signature over an owner of risk, not disguised as inspection, because that disguise is precisely how a quality claim smuggles itself back in after being refuted. Only accountability and emergence survive, and neither is a quality argument. The paper adopts a **dated-measurement rule** — pre-2026 findings on model limitations are cited as history of the field and are inadmissible as live constraints — and notes the rule's asymmetric consequence: findings about *human* limitations do not decay comparably, so the human-factors literature on automation complacency remains admissible while the model-capability literature does not. Because a thesis this strong is worthless as a slogan, the paper specifies the discriminating experiment — same seed, same agent team, arms with and without human intervention, blind grading, matched *money* rather than matched time, best available instrument on both sides — and names the result that would refute it. The accompanying capability scan is reported without selection: the largest current measurement of AI code review (278,790 conversations, 2026-03) concludes that human oversight remains critical, and the last independent blind human-comparator measurement of professional deliverables (2025-10) went against the strong claim. The paper's position is that both are answerable — the first by construct, the second by date — and that saying so plainly is the only version of this argument worth making.

## 1. Thesis and non-claim

> `STRONG CLAIM` On engineering and on taste, frontier models of the Mythos class are at general-intelligence level for software delivery work as of July 2026. The correct operating unit is the whole lifecycle. And the operational consequence, which is the claim this paper exists to make: **human-in-the-loop and human-on-the-loop are net-negative for SDLC work.** A human inserted into the delivery loop does not add a check. They add noise, latency, plan destruction and a corrupted preference signal, and the harm compounds across runs.

This is stated at full strength and is not hedged. It is a proposition to be tested, not a mood. Section 11 says what would show it false and specifies the study that would do it.

Note precisely what has been given up relative to earlier revisions of this paper. Revision 1 held that human selection was the main remaining gate. Revision 2 held that human participation was *optional* — present the choice, proceed by default. Both are subordinate to the present claim and both are too weak. "Optional" implies that exercising the option is neutral. It is not. Exercising it is expected to make the output worse, and the design consequence is different: an optional feature is offered, whereas a harmful one is *bounded* and its use is *measured*.

### 1.1 What "human-second" means now

The title is retained and its meaning is changed. In revision 1 "human-second" meant second in the *execution order* — humans act after agents, reviewing. That reading is now the thing the paper argues against.

**"Human-second" now means second in the accountability chain.** The agent team is first: it authors intent, decides, executes, assures and operates. The human is second in the sense of being the party that answers for the result — the signatory, the owner of residual risk, the entity a regulator or a court can address. Second in liability, not second in the queue for the keyboard. The two readings have been conflated throughout the human-AI teaming literature, and untangling them is section 8.

### 1.2 Three clarifications, because the title invites three misreadings

**This is not a claim about human worth, rank, or legal standing.** It is a claim about a specific causal question: does routing an SDLC decision through a human improve the output? The paper answers no and says how to check.

**"Net-negative" is a claim about the average, and averages have tails.** The paper does not claim that no human intervention has ever improved an outcome. It claims that the expected effect is negative once latency, plan destruction and signal corruption are costed, and that the burden of proof sits with the intervener to show their intervention changed anything. That burden has, to this paper's knowledge, never been discharged with a dated 2026 measurement.

**Not every technical decision is normatively neutral.** Architecture, privacy, accessibility, security, labour and distributional choices encode values. Saying the model has better engineering taste is not saying it holds the mandate to settle contested values on an institution's behalf. That is a legitimacy argument, treated in section 8, and it is deliberately *not* a competence argument.

### 1.3 What this paper explicitly does not claim

- It does not claim the *harness* is solved. The diagnosis this repository starts from is that agents go wrong from a missing habit of researching before working, not from missing capability. Where a gap appears, the default attribution is harness, not model, and any attribution to model capability requires a dated 2026 measurement.
- It does not claim legal compliance, sector clearance, or fitness for high-consequence domains.
- It does not claim that removing the human from the quality path removes the *need* for assurance. It relocates that need entirely onto engineered, independent, machine-checkable assurance, which is a heavier obligation, not a lighter one (§6.3).

## 2. Research questions

1. Does human intervention in agent-led delivery improve or degrade output quality, wall-clock time, and downstream defect rate? This is the primary question and everything else is subordinate to it.
2. By which mechanisms does intervention harm, and can they be separated and measured independently?
3. Do human-in-the-loop and human-on-the-loop fail differently, and does late on-the-loop intervention cost more than early in-the-loop intervention?
4. When the agent team derives intent by research and mining rather than by elicitation, does the derived intent match revealed stakeholder preference better or worse than elicited intent?
5. What is the correct unit of delegated autonomy — a phase, a task class, or the whole lifecycle?
6. How should proposal, decision, execution, assurance, release, recovery, and risk-acceptance authority be allocated once quality is no longer a reason for a human gate anywhere?
7. Which traceability, containment, observability, privilege, and rollback mechanisms make whole-lifecycle agent execution governable and investigable *without* a human reviewer?
8. Which of the three durable reasons for human participation — complementarity, normative/developmental, emergence — survives, and in which domains?
9. What institutional records keep responsibility assignable when authorship, selection, and execution are all automated, and can accountability be discharged without inspection?

## 3. Definitions

**Agent-first execution.** Agents perform the majority of measured technical work *and originate the intent that governs it*, within explicitly delegated bounds. Heavy use of an assistant is not sufficient; neither is an agent that executes a human-authored plan well.

**Human-second.** The human is second in the accountability chain, not in the execution order. See §1.1.

**Human-in-the-loop (HITL).** A human occupies a position *inside* the execution path. Progress depends on their act: an approval, a selection, an answer to a question. HITL failure is **blocking and injection** — the system waits, and what arrives is a human-quality decision substituted for an agent-quality one.

**Human-on-the-loop (HOTL).** A human monitors from outside the execution path and may intervene. Progress does not depend on their act. HOTL failure is **late intervention**: the intervention lands after the plan has elaborated, when unwinding costs most and the intervener's context is stalest. It also produces the complacency failure (§7.4, M6), because a monitor with nothing to do stops monitoring.

The two are separated throughout because they are usually conflated, and their remedies are opposite: HITL is fixed by removing the dependency, HOTL by removing the monitor. Substituting HOTL for HITL — the standard reform — trades a known cost for a worse one.

**Intervention.** Any human act that changes what the agent team would otherwise have done. Distinguished from **disclosure**, where the system reports what it decided and why, and nothing changes as a result.

**Living intent (revised).** A continuously revised object containing goals, priorities, constraints, prohibitions, non-functional posture, audience typing, taste commitments, acceptance criteria, and unresolved judgments — **derived by research and mining, not elicited** — versioned with the evidence and the derivation that produced each entry.

**Mining.** Systematic derivation of intent components from corpora and signals rather than from an interview. Five classes in §6.1: taste, judgment, skill, harness, collective-wisdom.

**Living blueprint.** An inspectable model of architecture, assumptions, interfaces, controls, tests, deployment strategy, and unresolved technical choices, continuously reconciled with implementation and evidence.

**Runtime assurance.** Evidence from evaluation and operation: checks, observations, incidents, security findings, recovery outcomes. Sampled and fallible.

**Presented choice.** A differentiated option set *disclosed* to a human, with one option already selected and executing. Under revision 3 this is disclosure for accountability and for signal capture, not an invitation to intervene, and §6.4 treats the difference as a design obligation rather than a nicety.

**Accountability.** The property that a named party answers for a result — can be asked, sanctioned, sued, or replaced. Distinguished sharply from **review**, the act of inspecting work to improve it. §8 argues these have been systematically conflated and that the conflation is the main surviving vector for the refuted quality claim.

**Preference signal.** The accept/reject/edit record used to derive taste (§6.1). Its integrity is a first-class system property because corruption of it is the one harm mechanism that compounds across runs rather than staying local.

**Independent assurance.** Evaluation separated enough in incentives, context, permissions, implementation, and error sources to reduce common-mode failure. A second invocation of the same model is not independent by definition.

## 4. Evidentiary standard: the dated-measurement rule

This section replaces revision 1's "Current empirical boundary", which used assistant-era findings as live constraints — a category error of the same kind as bounding a 2026 system with a 2011 measurement.

### 4.1 The rule

> `RULE` A claim about what current systems *cannot* do requires a measurement of a current system, dated. Findings measured on earlier model generations are admissible as **history of the field** and inadmissible as evidence about Mythos-class systems. Where a limitation is suspected but no current measurement exists, the paper writes **`UNMEASURED ON CURRENT MODELS`** and treats it as an open measurement opportunity, not as grounds for inserting a human.

Two asymmetries justify the rule rather than mere optimism.

**Capability measurements decay, because the measured artifact is gone.** A benchmark result is a joint property of model, scaffold, interface, tool set, environment and task construction. When any of these is superseded, the estimand no longer names anything that exists. This is not a claim that the newer system is better; it is a claim that the older number is not *about* it.

**Human-side measurements do not decay comparably.** Human specification bandwidth, working memory, availability, consistency, vigilance decrement and recency bias are stable on a decade scale. This has a consequence the rule's critics usually miss: **the human-factors literature on automation survives the rule while the model-capability literature does not.** That is not convenient special pleading — it follows directly from the rule's own justification, and it is why §7.4's complacency mechanism can be argued from 1983 work while §4.2's code-quality findings cannot be argued from 2023 work. If the asymmetry were reversed, the rule would be inconsistent and should be discarded.

### 4.2 Dated history, cited as history

Recorded because deleting them would falsify the research record. Explicitly not live constraints.

> `DATED HISTORY` Original SWE-bench (2023) tested issue resolution in 12 Python repositories; outcomes varied by model, retrieval and scaffold ([Jimenez et al.](https://arxiv.org/abs/2310.06770v3)). SWE-agent (2024) found interface, command, feedback and guardrail effects in its evaluated setting ([Yang et al.](https://arxiv.org/abs/2405.15793v3)). These characterise the 2023–2024 agent generation. Their surviving contribution is one methodological point — measured coding capability is a property of a model–interface–tool–environment *system* — and nothing about current capability.

> `DATED HISTORY` Assistant-era developer studies: 95 professional programmers with Copilot completed a bounded JavaScript HTTP-server task 55.8% faster than controls ([Peng et al.](https://arxiv.org/abs/2302.06590v1)); a 24-person study reported difficulty understanding and debugging suggestions ([Vaithilingam et al.](https://doi.org/10.1145/3491101.3519665)); a 47-person study reported less-secure solutions with greater confidence in their security ([Perry et al.](https://doi.org/10.1145/3576915.3623157)). These measured 2022–2023 autocomplete-class assistants with a *human* as the executor. They are inadmissible as evidence that current agents produce insecure or incomprehensible work. Note in passing that the Perry finding is a measurement of a *human* misjudging quality while feeling confident, which is closer to this paper's thesis than to its opposite — but the paper claims no support from it, because the rule cuts both ways.

> `DATED HISTORY` "AI slop", code-churn and technical-debt claims drawn from assistant-era repository telemetry are excluded outright, per [`../research/evidence-admissibility-ledger.md`](../research/evidence-admissibility-ledger.md) §II.C, which records that the aggregate-trend source lacked per-developer or per-commit AI-use exposure and cannot support a causal claim even about its own period.

### 4.3 What a current measurement looks like, and the one we have

> `EVIDENCE (2026)` METR's time horizon is the human-expert task duration at which an evaluated model-and-scaffold is predicted to succeed at a stated probability. It is *not* the wall-clock time an agent can safely work unattended ([Kwa et al.](https://arxiv.org/abs/2503.14499v4)). In the dated Time Horizon 1.1 update, METR describes a suite emphasising clean, self-contained, automatically scored work and warns that measurements above 16 hours are unreliable with that suite ([METR, 2026-01-29](https://metr.org/blog/2026-1-29-time-horizon-1-1/)).

This is the correct *form* of a current claim: a named system, a named scaffold, a date, an estimand, and the authors' own stated limits. Its ceiling is a property of the suite rather than of the systems measured — METR says so. It does not measure Mythos-class systems on messy repository-scale delivery and therefore neither supports nor refutes this paper's thesis.

Applying the rule to the field's most-cited numbers produces a recency audit, and the audit is itself the finding ([scan §2.0](../research/2026-07-30-mining-and-capability-scan.md)). The canonical support for "humans win on long horizons" is RE-Bench (2024-11-22): 61 human experts, 71 eight-hour attempts, agents scoring 4× higher at a two-hour budget and humans exceeding agents at eight hours — on Claude 3.5 Sonnet and o1-preview, **20 months old, predating agentic harnesses entirely**. PaperBench (April 2025) put a best agent at 21.0% replication against an ML PhD cohort at 41.4% — **15 months old**. On METR's own doubling estimate these sit several capability doublings in the past. They are history. Anyone citing them as current is describing systems that no longer exist, which is the failure this repository exists to name.

The same discipline applies in reverse, and this is where it costs the paper something: **the last time an independent party put human expert deliverables against a frontier model under blind grading was October 2025.**

### 4.4 The register, updated against the scan

Each row states what is now known. Where the scan found a measurement, the row is no longer `UNMEASURED` — including where the measurement is unhelpful.

| # | Question | Status after the scan | What remains owed |
|---|---|---|---|
| U1 | **Does human intervention improve or degrade agent-led output?** | `UNMEASURED ON CURRENT MODELS` — and the nearest evidence is adverse (§4.6) | The discriminating experiment, §11.1. Primary. |
| U2 | Do current systems produce lower-quality architecture than expert humans? | `NO HUMAN ARM EXISTS` — two 2026 architecture benchmarks, neither with a human. R2ABench (arXiv 2604.06683, 2026-04-08): 68 projects, PRD → PlantUML, models produce syntactically valid views but **edge hallucination is the dominant failure mode** and *"structural fidelity does not guarantee requirement coverage or traceability."* SAKE (arXiv 2606.29520, 2026-06-28): 2,154 expert-curated multiple-choice questions — an exam, not an artifact | R2ABench's 68 projects with N practising architects added, matched **money** budget, blind grading on coverage, traceability and a 12-month change-cost proxy. The rubric exists; only the human arm is missing |
| U3 | Is model taste ranked below human taste in blind evaluation? | `NEVER MEASURED, AT ANY CAPABILITY LEVEL`. Design Arena and WebDev Arena run crowdsourced Bradley-Terry preference voting across 190+ countries — **model versus model only, never a human-designer arm**. The comparative design literature that exists compares AI and humans **as evaluators, not as producers** | Inject anonymised human-designer submissions into Design Arena's existing pool. Protocol, voters and Elo machinery already exist; the scan notes adding the arm would be cheap |
| U4 | Does derived intent diverge from revealed preference more than elicited intent? | `NO PRIOR ART`. Taste mining is research-stage and **regressing in production**; judgment mining is unbuilt and unnamed. PrefEval (Feb 2025) measures adherence to *stated* preferences — a different and much easier task | Predict which of two options a party selects, from artifact history, scored on held-out sets against **two** baselines: majority class, and *a colleague who knows them* |
| U5 | Which harm mechanism (§7.4) dominates, and do any have positive sign? | `UNMEASURED` in decomposition; M6's classical form is supported (§7.4) and M1's grader-bias component is now measured (§4.7) | Mechanism-decomposed arms, §11.2 |
| U6 | Does HOTL cost more than HITL? | `UNMEASURED ON CURRENT MODELS` | Intervention-timing arms, same seed |
| U7 | Does the preference model degrade after human corrections are admitted? | `UNMEASURED ON CURRENT MODELS` | Longitudinal held-out taste accuracy, correction stream versus none |
| U8 | Do agents degrade over long horizons distinguishably from harness limits? | `LAST MEASURED 2024-11` (RE-Bench) — stale by 20 months and by several doublings | Re-run RE-Bench with 2026 models and 2026 harnesses. Until then "humans win past 8 hours" is an assertion about Claude 3.5 Sonnet |
| U9 | Is prompt injection exploitable against current delivery harnesses at a rate that matters? | `UNMEASURED` for prevalence; threat class established (§4.5) | Red-team prevalence against a named 2026 harness and defence stack |
| U10 | **Does the human's final check catch anything?** | `NEVER MEASURED BY ANYONE` | Inject known defects of graded severity into a finished deliverable; measure human detection rate at a fixed time budget against an adversarial agent reviewer at **matched cost**. If human detection is at or below the agent reviewer's, the final check is an accountability ritual and not a quality gate — which is precisely §8's distinction, decided empirically |

U10 deserves emphasis. It is the single cheapest experiment in this programme, it directly adjudicates §8's central claim, and nobody has run it.

### 4.5 One constraint that is architectural, not capability-dated

> `EVIDENCE` Indirect prompt injection is a demonstrated attack class for LLM-integrated applications that process attacker-controlled content and hold tools or privileges ([Greshake et al.](https://doi.org/10.1145/3605764.3623985)).

This survives the rule because it is not a claim about model competence. It is a claim about an architecture in which untrusted input and privileged action share a channel — and repositories, issues, dependencies, logs, websites and documents are all attacker-reachable. A more capable model does not dissolve the channel; capability and privilege travel together, so it may widen the blast radius. Note that this is *not* an argument for a human reviewer: a human cannot detect an injected instruction buried in a dependency's changelog either, and believing otherwise is the complacency mechanism in advance. The remedy is channel separation and privilege bounding, both machine-side.

### 4.6 The current evidence that cuts against this paper, stated first

A paper that excludes stale adverse findings owes the reader unusual candour about fresh ones. Two exist and neither is dismissed here.

> `EVIDENCE (2026-03-16)` *Human-AI Synergy in Agentic Code Review* (arXiv 2603.15911) analysed **278,790 code-review conversations across 300 open-source GitHub projects**. Humans supplied feedback types AI did not — understanding, testing, knowledge transfer. **AI suggestions were adopted at significantly lower rates than human suggestions; over half of unadopted AI suggestions were either incorrect or superseded by a better fix; when adopted, AI suggestions produced significantly larger increases in code complexity and size.** Human reviewers took **11.8% more rounds** reviewing AI-generated code than human-written code. The authors conclude that AI can scale defect *screening* while human oversight remains critical.

This is the largest and freshest measurement bearing on §7's thesis and it points the other way. Three things are true about it simultaneously and all three should be held.

**It is genuinely adverse.** The complexity-inflation finding is a specific, quantified defect in AI-authored change, and "over half of unadopted suggestions were incorrect" is a direct measurement of decision quality, not a survey of opinion. A paper claiming human review is net-negative must confront a 278,790-conversation study concluding the opposite.

**Its construct is not this paper's system, and the gap is large.** The corpus is 2025-to-early-2026 GitHub *review bots* — a model invited to comment on a diff, with no research phase, no derived intent, no independent evaluator, no lifecycle ownership. That is the L2 assistant configuration this paper argues against, measured in the role this paper argues is the wrong role. It also measures *AI as reviewer*, whereas §7's claim is about *human as reviewer*, and the two are not converses.

**It is observational, not randomised.** Adoption rate is a measure of what reviewers accepted, not of what was correct, and adoption is exactly the variable the grader-bias finding in §4.7 shows is depressed by AI provenance. The complexity finding is not vulnerable to that objection; the adoption finding largely is.

The honest position: **this study is the strongest current reason to think §7's thesis is wrong, its construct differs from the system under discussion in ways that plausibly explain the result, and the discriminating experiment in §11.1 is designed to tell those apart.** If a randomised replication on frontier-agent-authored work with a research phase reproduces the complexity inflation and the adoption gap, AF1 fires and this paper is wrong.

> `EVIDENCE (2025-10-05)` **GDPval** (arXiv 2510.04374): 1,320 real-world tasks across 44 occupations in the nine largest US GDP sectors, built from the work of professionals averaging 14 years' experience. A domain expert sees only the task and two unlabelled deliverables — the model's and a human expert's — and ranks them. Genuinely blind, genuinely human-comparator, expert-graded. At launch the best model reached **47.6% win-or-tie**, meaning **human experts were preferred 52.4% of the time**.

**As of October 2025, the strong claim of §1 was falsified on the best-designed instrument in existence.** The paper states this rather than burying it. What has happened since is a vendor-published figure of **83% win-or-tie for GPT-5.4 (2026-03/04), with no independent replication**; and the independent verification effort, GDPval-AA v2, **removed the human arm** — it now runs blind pairwise comparison model-versus-model with an LLM judge, producing an Elo ladder (Claude Opus 5 at 1,861 as of July 2026) and framing models as *"approaching the quality of work produced by human experts."*

So the evidential position is precisely this: **the strong claim was refuted 9.5 months ago on an independent instrument, is asserted by a vendor number 4 months ago that nobody has replicated, and the instrument that could replicate it has stopped measuring the thing.** That is not a comfortable position and the paper does not pretend otherwise. It is, however, a *dated* refutation on a fast-moving quantity, which is the one circumstance in which this paper's own rule says to go and measure again rather than to conclude.

### 4.7 The current evidence that supports it

> `EVIDENCE (2026-04-28)` **Machine-designed harnesses beat human-designed harnesses.** An evolved harness (arXiv 2604.25850) reached **77.0% pass@1 on Terminal-Bench 2 against the human-designed Codex-CLI harness at 71.9%**, also beating human-designed OpenCode and Terminus-2, with cross-model transfer of +5.1 to +10.1pp and 12% fewer tokens on SWE-bench-verified. The Darwin-Gödel-machine line independently shows self-modification taking SWE-bench 20.0% → 50.0% (ICLR 2026).

This is a dated, blind, direct human-versus-machine comparison on an engineering artifact, and the machine won. It is the best-evidenced instance of the strong claim anywhere in the scan — and it is about *engineering the thing that engineers*, which makes it the most load-bearing possible case for a paper arguing that the agent team should own its own harness (§6.1, harness mining). Its scope is narrow and it should not be generalised to product engineering without saying so.

It also carries a finding that constrains this paper's own recommendations: gains concentrated in **tools, middleware and long-term memory**, and **"factual harness structure transfers while prose-level strategy does not."** Writing "research before you work" into a system prompt is exactly the form of intervention that does not transfer. The research habit must be a component — a phase with tools, an artifact it must emit, and a check that fails without it — not an instruction.

> `EVIDENCE (2026-06-03)` **The human grader is a biased instrument, and the bias is largest under careful review.** *Frontiers in Psychology* (10.3389/fpsyg.2026.1827956): three experiments, n=65/126/127. **All stimuli were AI-generated; only the label was manipulated.** Identical artifacts labelled "AI" scored **M=4.87** versus **M=5.29** labelled human-created — a **−0.424 penalty on a 7-point scale for the label alone**, roughly 6% of scale. Under cognitive load (automatic processing) the gap collapses to **−0.112**; under controlled processing it is **−0.452**, about four times larger. Semantic framing cuts it from −0.400 to −0.120.

Read the direction of the moderation carefully, because it is the part that matters here. The penalty is a **deliberative** artefact, not a perceptual one — it grows precisely under the slow, attentive, controlled processing that a conscientious reviewer applies. **The more carefully a human reviews AI-authored work, the more they discount it for reasons unrelated to the work.** That is a measured 2026 mechanism supporting M1 (§7.4), and it means every non-blind review process — which in 2026 is nearly all of them — is systematically miscalibrated against the artifact it is reviewing.

Two boundaries. It does not show AI output is better; it shows the instrument reads low. And it does **not** apply to GDPval, whose graders were blind to source — so §4.6's adverse result stands undiscounted by it.

> `EVIDENCE (2026)` **Asymmetric critique works; symmetric debate does not.** Five multi-agent-debate frameworks across nine benchmarks failed to consistently beat single-agent baselines (ICLR 2025); blind peer review *among* agents beat larger single-agent systems on creative writing (Jan 2026); and separating evaluator from generator is necessary because self-evaluation bias is real (Anthropic, Mar 2026).

This directly supports §7.1's independence condition and directly refutes the naive version of it. Multiplying agents does not buy assurance; **separating the evaluator from the generator does.** A design that adds agents symmetrically and calls the result review has bought correlated confidence.

### 4.8 The asymmetry of missing evidence

On architecture, on design taste, and on judgment prediction, the falsifying experiment has never been run — not once, at any capability level. The scan puts it plainly: anyone asserting that humans have better design taste in July 2026, *and anyone asserting the reverse*, is stating a preference rather than reporting a measurement.

But the missing evidence is not neutral ground, and this is the one inferential step the paper takes from an absence. **The measuring instrument is known to read low for one side.** §4.7's label-penalty result establishes that human graders discount identical work by ~6% of scale when it is marked AI, and that the discount is largest under exactly the deliberative processing a careful evaluator uses. So *"nobody has measured it, therefore keep the human"* is not the cautious position. It is an unsupported position that happens to feel cautious, and it defaults to the reading of a biased instrument.

This does not make the strong claim true. It makes the default that the human wins unearned.

## 5. Authority is multidimensional

A scalar "autonomy level" hides the distribution of power, and under the net-negative thesis it hides something worse: it lets one dial conflate *quality* control with *legitimacy* control, which is the conflation this paper is trying to break.

| Authority | Question | Default under the thesis | Why | Example control |
|---|---|---|---|---|
| Proposal | Who may suggest a change? | Agent | Quality | Broad agent access to draft branches |
| Decision | Who selects among options? | Agent | Quality | Recorded selection with derivation and rationale |
| Execution | Who may modify code or environments? | Agent | Quality | Scoped service identity and sandbox |
| Assurance | Who may declare checks satisfied? | Independent evaluator — agent or deterministic, never the implementer | Quality | Separate evaluator, immutable evidence |
| Release | Who may expose consequences? | Agent within a consequence band; named institution above it | **Legitimacy** | Band gated by blast radius, not by review |
| Recovery | Who may isolate, suspend, or roll back? | Either party, always, unilaterally | Safety | Independent break-glass |
| Risk acceptance | Who may accept unresolved risk? | Named accountable institution or person | **Legitimacy** | Recorded acceptance; non-delegable |

Read the "Why" column carefully, because it carries the paper's structure. **Not one row assigns a human a task for reasons of quality.** The two rows where a human is required are required for legitimacy — someone must be answerable — and the one row where a human is retained unconditionally is retained for safety, because reversibility is what makes agent-default execution defensible at all. Recovery is deliberately not gated on judgement: a human who pulls the switch wrongly costs a rollback, whereas one who cannot pull it costs an incident.

> `INFORMED HYPOTHESIS` Multidimensional allocation contains failure better than a single global autonomy setting, because it permits full proposal, decision, execution and assurance autonomy without conceding release or risk-acceptance authority — and, crucially, without letting a legitimacy requirement be quietly re-implemented as a review queue.

Fails if scalar policies produce equal or better outcomes with less complexity (AF7).

## 6. The three-object control architecture

The architecture survives — living intent, living blueprint, runtime assurance — but the first object changes kind. It was an input. It is now an output that is continuously revised.

### 6.1 Living intent is mined, not elicited

This is the central surgery.

Revision 1 said intent contains normative commitments and unresolved questions, and that changes to goals, prohibitions or risk tolerance require an authorised human decision. The first half stands. The second assumed the *origin* of intent was a human decision, and that is withdrawn. Under the net-negative thesis, requiring a human to author intent is the harm mechanisms of §7.4 applied at the point of maximum leverage: a subjective, low-bandwidth, unavailable, recency-biased source becomes the root of every downstream decision, and the error is not local — it propagates through every option the system generates.

> `FRONTIER PROPOSITION` Living intent is **derived**. Its entries are produced by research and mining over domain literature, comparable and competing products, failure-mode and incident corpora, regulatory and standards patterns, prior outcomes of this team on this codebase, and the accept/reject/edit signal history. Each entry carries its derivation and its evidence. Human input enters as a *weighted signal into* the derivation, recorded as such, and never as its root.

The seed is a one-line idea. The agent team does not interrogate the human to expand it; it self-grills through research, mining and multi-agent critique. Five mining classes, distinguished because they draw on different corpora and fail differently:

| Class | What it derives | Representative sources | Build status, 2026-07 | Characteristic failure |
|---|---|---|---|---|
| **Taste mining** | Aesthetic, interaction and product-shape commitments; what "good" looks like in this category | Comparable products, design systems, category conventions, this team's accepted/rejected artefacts | **Research-stage; production capability regressing.** No evaluation exists | Converging on category median; mistaking prevalence for quality |
| **Judgment mining** | Trade-off policy when cost, risk, latency and scope conflict | Post-incident writeups, architecture decision records, published retrospectives, prior accept/reject record | **Unbuilt, and unnamed before this repository.** No prior art of any kind | Overfitting to loud failures; survivorship in published retrospectives |
| **Skill mining** | Executable competence for the specific job | Skill registries and marketplaces — skills.sh / skillsmp.sh, Claude Skills, Hermes skills — and internal skill corpora | **Built and measured.** Registries are saturated; the deriving loop exists and is evaluated | Unvetted third-party skills as a supply-chain and injection surface |
| **Harness mining** | The loop shape: research patterns, debate protocols, status formats, escalation rules | Existing agent harnesses and their published operating patterns; this team's meta-loop history | **Built, measured, and beating human harness designers** (§4.7) | Copying a harness whose assumptions do not hold locally; prose-level strategy does not transfer |
| **Collective-wisdom mining** | Consensus *and its dissent*: what the field believes and who credibly disagrees | Practitioner corpora, standards bodies, issue trackers, community argument | Registry layer saturated; **no deriving loop, no persisted org model, no evaluation** | Laundering popularity into authority; discarding the minority position that was right |

The build-status column carries a finding the scan states directly and this paper should not soften: **the two mining classes that automated are exactly the two with deterministic verifiers.** Skill mining and harness mining have unit tests and benchmark scores to optimise against. Taste, judgment and constraint mining do not, because they require modelling a person or a domain, and that is why they remain research-stage or unbuilt. The registries the owner named — skills.sh, skillsmp, Claude Skills, Hermes skills — are almost entirely the *registry* layer: searchable libraries of installable capabilities, not running loops that derive new artifacts from experience.

> **This paper's central architectural bet is therefore that a verifier can be constructed for the second kind of mining**, and the honest ordering is to build the measurement before the mechanism. U3 and U4 in §4.4 are, precisely, the specifications of the missing verifiers.

> `MEASUREMENT OWED` No source establishes the *quality* of mined intent relative to elicited intent. That is U4. The nearest prior art, PrefEval (Feb 2025), measures adherence to *stated* preferences — a different and much easier task than inferring unstated ones. The two baselines that make U4 meaningful are majority class **and a colleague who knows the party**; a taste-mining system that cannot beat a well-acquainted colleague has not demonstrated anything.

Three properties keep derived intent honest.

**Derivation is recorded, so intent is contestable.** An entry that cannot show what produced it is a hallucinated constraint and is treated as one.

**Contradiction is surfaced, not resolved silently.** Mining across corpora produces conflicting commitments; the uncertainty register holds them open rather than laundering them into confident prose.

**Normative entries are flagged as normative**, so that the small ratification surface (§8) can be separated from the large epistemic one. If they cannot be flagged, the whole object falls into the ratification path and the bottleneck returns.

> `EXTRAPOLATION` The direction of travel is that the accept/reject/edit history becomes the dominant term in taste mining and external corpora become the prior — the system converges on *this* institution's taste rather than the category's. If so, the frequency with which anything needs disclosing at all falls, and decisions-per-human-minute rises with no change in model capability. Labelled as extrapolation; unmeasured. Note the tension with §7.4's M3: the same channel that would carry this convergence is the channel that corrupts the preference model. Which effect dominates is U7.

### 6.2 Living blueprint

Unchanged in kind: the agent team's current technical model, including assumptions and uncertainty, continuously reconciled with implementation and evidence, versioned, machine-inspectable where possible. No conceptual novelty is claimed from renaming an evolving specification. What changes is scope — the blueprint now spans operations and evolution, because those phases are inside the delegated unit rather than downstream of it.

### 6.3 Runtime assurance carries the load the reviewer used to carry badly

NIST SSDF recommends protected environments, integrity, provenance, change tracking, testing and vulnerability response ([NIST SP 800-218](https://doi.org/10.6028/NIST.SP.800-218)). SLSA provenance describes how an artifact was produced ([SLSA v1.2](https://slsa.dev/spec/v1.2/provenance)). OpenInference defines conventions for instrumented agent and tool traces ([OpenInference](https://arize-ai.github.io/openinference/spec/)).

> `EVIDENCE` These specify recommended outcomes, selected artifact-production provenance, and selected instrumented spans respectively. None demonstrates complete attribution, complete reconstruction, or improved incident outcomes.

> `INFORMED HYPOTHESIS` Combining attributable identities, protected changes, evidence-producing tests, staged release and observable tool execution makes agent-authored changes easier to contain and investigate.

This section is heavier under revision 3 than under revision 1, and the paper should not pretend otherwise. **Removing the human reviewer does not remove the need for assurance; it removes the pretence that a human reading a diff was providing it.** Everything the reviewer was nominally doing must now be done by something that actually does it: deterministic checks, independent evaluators, staged exposure, observable execution, fast reversal. This is a strictly larger engineering obligation than a review queue, and a team that deletes the reviewer without building it has not implemented this paper — it has skipped a step and cited a paper.

Neither observability nor provenance proves correctness, and sensitive traces create their own privacy and security exposure.

### 6.4 Disclosure is not a loop, and the option surface is the load-bearing unsolved problem

The system discloses what it chose: **3–5 sharply differentiated packages, not 15 micro-variants**, each stating functional scope, non-functional posture, target audiences, a full-stack sketch, cost/risk/time/complexity trade-offs, residual uncertainties, and acceptance criteria — plus an explicit escape route. One is already selected and executing.

Under revision 2 this was framed as an option offered for intervention. Under revision 3 it is **disclosure**, serving three purposes, none of which is quality improvement: it makes the decision legible for accountability; it captures a preference signal *if* one is volunteered; and it makes the system contestable rather than opaque. A design that presents options in order to elicit a choice has re-implemented HITL with a friendlier label, and the difference is visible in one place — what happens to the wall clock while nobody answers.

Two open design questions, posed rather than answered.

**What artefact makes an accountability signature meaningful without becoming a review?** §8 argues a signature does not require reading the diff. But it does require *something*: a claims-and-evidence sheet keyed to acceptance criteria, a decision log, a running preview. Which of these supports answerability without smuggling inspection back in is unresolved, and it is the most important unanswered design question in this paper.

**How is an unsolicited human note absorbed without a replan?** If a human volunteers input anyway — and they will — absorbing it must cost less than the plan destruction it would otherwise cause (§7.4, M2). Treating volunteered input as a *signal to be weighed* rather than an *instruction to be obeyed* is the mechanism, and building it is unsolved.

## 7. Whole-lifecycle execution and the case against the loop

### 7.1 The unit of autonomy is the lifecycle

A system that researches requirements but is handed an architecture is a level-2 assistant wearing a level-4 badge. The decisions couple: an audience assumption made in discovery is an availability target in operations; a security posture chosen at architecture is a release-band policy later. Splitting the lifecycle across a human boundary re-imports the coordination cost the delegation was meant to remove — and inserts a harm channel at each seam, which is why phase-handed delegation is expected to underperform whole-lifecycle delegation on this paper's account rather than merely equal it.

A candidate loop, with no human position in it:

1. take the seed and derive intent by research and mining (§6.1);
2. record assumptions, contradictions and unresolved decisions in the uncertainty register;
3. generate a differentiated option set, select, and disclose;
4. delegate to specialised executors under least privilege;
5. run deterministic checks and independent evaluators;
6. escalate only on legitimacy boundaries — irreversibility, consequence above band, contested normative commitment — never on uncertainty alone;
7. stage release and observe;
8. reconcile evidence with the blueprint and revise intent, recording each revision's derivation.

Step 6 is where most designs fail. Escalating on uncertainty routes the hardest problems to the *least* informed participant, which is exactly backwards, and it is how a legitimacy gate degenerates into a quality gate.

> `FRONTIER PROPOSITION` Nested agent review can replace routine human technical review wherever assurance independence is demonstrated and common-mode error is measured. The condition is *independence*, not human presence. A second invocation of the same model under the same prompt is not independent, and multiplying agents without engineering independence buys correlated confidence — worse than no confidence, because it looks like agreement.

This is no longer purely a hypothesis. §4.7's third finding resolves the shape of it: **symmetric multi-agent debate does not beat single-agent baselines, and asymmetric critique with the evaluator structurally separated from the generator does.** The design consequence is specific and often ignored — an assurance architecture is not made independent by agent count, by model diversity, or by adversarial prompting. It is made independent by giving the evaluator different inputs, different tools, different success criteria, and no visibility of the generator's reasoning. Anything less is self-evaluation with extra steps, and self-evaluation bias is measured.

A Simplex-style separation between a capable controller and an assured fallback motivates, without validating, independently enforced safety envelopes for selected deployment actions ([Seto et al.](https://doi.org/10.1109/ACC.1998.703255)). Architecture and product decisions frequently lack a simple safe fallback, bounding the analogy.

### 7.2 HITL and HOTL fail differently

Conflating them is why the standard reform — "move from in-the-loop to on-the-loop" — is expected to make things worse rather than better.

| | Human-in-the-loop | Human-on-the-loop |
|---|---|---|
| Position | Inside the execution path | Outside, monitoring |
| Progress depends on the human | Yes | No |
| Primary failure | **Blocking and injection** | **Late intervention** |
| When intervention lands | Early, before elaboration | Late, after the plan has committed |
| Cost of the intervention itself | Substitution of a worse decision | Substitution *plus* unwinding an elaborated plan |
| Intervener's context | Fresh but shallow | Stale and shallower |
| Characteristic degradation | Queue clearing without reading | Vigilance decrement; monitor stops monitoring (§7.4 M6) |
| Latency profile | Bounded by human availability, always | Zero until it isn't, then large |

The predicted ordering is: **no loop < HITL < HOTL** in total harm. HOTL is worse because it retains the substitution cost, adds unwinding cost, degrades the intervener through disuse, and — most corrosively — *feels* cheap because most of the time nothing happens. An organisation measuring intervention frequency will conclude HOTL is nearly free. The cost is concentrated in the rare intervention, and rare-and-expensive is exactly the distribution that average-based monitoring misses.

> `MEASUREMENT OWED` This ordering is U6 and is unmeasured. It is a prediction of the paper and one of its cleaner falsifiers: if late intervention costs *less* than early intervention, the model of intervention cost proposed here is wrong.

### 7.3 On what the loop was supposed to buy

The loop is conventionally justified by four things: catching errors, supplying missing context, exercising values, and satisfying oversight obligations. Take them in turn, because the thesis has to answer all four rather than the easiest one.

**Catching errors** is a quality claim, and it is the one the strong claim denies. It requires U1 to come out the paper's way, and if it does not, the thesis fails. This is stated first because it is the load-bearing one.

**Supplying missing context** is a complementarity claim (§8). It survives only in the narrow case of genuinely private information that exists in no corpus and produces no signal — an unannounced strategic intention, a relationship constraint, an unpublished commitment. That case is real and its scope is unmeasured; it is also not a *loop*, since it is a one-time input, not a recurring position in the execution path.

**Exercising values** is legitimacy, not quality (§8). It is satisfied by ratification of flagged normative entries, which is a small and boundable surface, not by review of the work.

**Satisfying oversight obligations** is a compliance question with jurisdiction-specific answers this paper does not have. Note only that oversight obligations generally demand that a party be *answerable* and that records exist — and that a loop is one implementation of that, not its definition. Whether any applicable regime demands inspection specifically is a clause-level question, owed and unanswered.

### 7.4 The six mechanisms of harm

Named and separated because a claim that intervention hurts is only testable if the mechanisms can be measured apart. They are ordered by locality — the last two are the ones that escape the run they occur in.

**M1 — Quality import.** A human decision substituted for an agent decision is, on the strong claim, a worse decision. The loop does not add a check; it adds a lower-quality sample. This is the mechanism most directly at stake in U1, and it is the one the paper loses if U3 goes the other way.

M1 has a second component that is measured rather than claimed, and it operates even if the first is false. **The human reviewer is a biased instrument, and the bias is largest under careful review** (§4.7): identical artifacts are discounted by ~0.42 on a 7-point scale for the AI label alone, with the penalty roughly four times larger under controlled processing than under cognitive load. A reviewer who takes their time discounts more. This means a human review step does not merely sample a possibly-worse judgement — it applies a systematic negative offset to the artifact *because of its provenance*, and the more conscientious the reviewer the larger the offset. Two consequences: any review process that is not provenance-blind is miscalibrated by a known amount and in a known direction; and rejection rates in non-blind review cannot be read as defect rates. The 2026 code-review study's adoption-gap finding (§4.6) is directly exposed to this, though its complexity-inflation finding is not.

**M2 — Plan destruction.** Mid-flight intervention invalidates a plan that was researched, costed and internally consistent. The replan cost is frequently larger than the correction's value, and it is asymmetric: a small stated change ("use Postgres instead") can invalidate an architecture derived under a different constraint set. This mechanism is a *coordination* cost and is the least contested in the paper — it holds even if M1 is false, because a correct correction still destroys the plan.

**M3 — Signal corruption.** Corrections mix genuine preference with fatigue, recency, politics and whatever the human saw last. Because §6.1 feeds accept/reject/edit history into taste mining, an unlabelled mixture of preference and mood becomes training signal for the intent layer. **This is the only harm mechanism that compounds.** M1 and M2 damage one run; M3 damages every subsequent run, and it does so invisibly, because a corrupted preference model produces confident, well-derived, wrong intent. This paper regards M3 as the most serious of the six and the least appreciated.

**M4 — Latency without quality.** Review adds wall-clock delay. If it does not change the outcome, it is pure cost. The design consequence is a burden-of-proof rule: **the intervener must show the intervention changed something**, and "I reviewed it and it was fine" is a report of zero value delivered at nonzero cost. Systems should record the change-rate of review, and a review step with a near-zero change rate should be deleted rather than celebrated.

**M5 — Bottleneck.** Human bandwidth caps throughput regardless of available agent capacity. Unlike M1, this does not require the strong claim at all: even a human who is *better* at every decision caps the system at their own rate, and the cap tightens as agent capacity grows. This is the mechanism that binds hardest over time, and it is developed further in the companion paper, *Beyond the Specification*, §7.3.

**M6 — Complacency and out-of-the-loop degradation.** A human kept nominally in the loop but practically idle is a *worse* reviewer than one who never was: skills decay, vigilance decrements, and the monitor comes to trust the automation precisely where trust is least warranted. This is the mechanism that makes HOTL worse than HITL.

> `INFERENCE (human factors; non-decaying)` The classical automation literature identifies this failure directly: automating the routine leaves the human the tasks automation cannot do while removing the practice that made them competent at those tasks, and monitoring for rare failure is a task humans perform poorly ([Bainbridge, *Ironies of Automation*, Automatica 19(6), 1983](https://doi.org/10.1016/0005-1098(83)90046-8)). Related work on automation use, misuse, disuse and abuse describes misplaced trust and monitoring failure in automated systems generally ([Parasuraman and Riley, *Human Factors* 39(2), 1997](https://doi.org/10.1518/001872097778543886)); situation-awareness theory motivates testing whether reviewers of agent-authored change lose codebase awareness (Endsley, 1995).
>
> **Admissibility note.** These are 1983–1997 sources being used in a 2026 argument, and the dated-measurement rule must be applied to them honestly rather than waived. They are admissible **because they measure humans, not models**, and §4.1's justification for the rule is that the model term moves while the human term does not. They are nonetheless labelled `INFERENCE` and not `EVIDENCE`: none studied software agents, none establishes an effect size for code review of agent-authored change, and the repository's admissibility ledger records the Endsley and Parasuraman entries as motivating rather than demonstrating. The Bainbridge and Parasuraman-and-Riley entries are **not yet in the ledger and their verification is owed.**

Two properties of the set matter for testing. **The mechanisms are separable**: M2, M4 and M5 hold even if the strong claim is false, because they are coordination and throughput costs rather than quality costs. And **their signs are not all assumed**: it is entirely possible that M1 is positive — that human decisions are better — and the paper's structure is designed so that finding this out refutes the thesis cleanly rather than being absorbed.

> `MEASUREMENT OWED` U5. No mechanism in this list has a measured effect size on a current system. The mechanism-decomposed design is §11.2.

## 8. Accountability is not review

This is the section the thesis most depends on, because conflating accountability with review is the last remaining route by which a refuted quality claim re-enters a system design. Revision 1 opened here with a list of seven human roles. That list is withdrawn: it catalogued jobs assumed to be human rather than arguing why any must be.

### 8.1 Three reasons, and only one is about quality

**Technical / complementarity.** The human supplies a capability or perspective the AI lacks. *This is a capability claim and the strong claim denies it.* It may be invoked only with a dated 2026 measurement of the specific gap. Absent that, an appeal to complementarity is curve-lag wearing a rigour costume. One narrow form survives and should be conceded plainly: **genuinely private information** — an unannounced intention, a relationship constraint, an unpublished commitment — exists in no corpus and produces no signal, so no research substitutes for stating it. That is not a claim that the model reasons worse; it is a claim about an access path. Its scope is narrow, its size unmeasured, and it must not be allowed to expand into a general licence for elicitation.

**Normative / developmental.** Participation has value in itself — for agency, learning, and the legitimacy of decisions made on others' behalf. *This survives, and it is not a quality mechanism.* It is why risk acceptance stays with a named person: not because they would choose better, but because someone must be answerable, and answerability cannot be delegated to a system that cannot be sanctioned.

**Emergence.** The target is not fully specified in advance and comes into being through the interaction. Human participation is *constitutive* rather than corrective: there is no ground truth research could have reached, because the preference does not exist until exercised. *This is the only reason that survives as a quality argument*, and it survives precisely because it is not a claim about the model being worse.

> **If the model is better at taste and engineering, then a human in the loop is an accountability mechanism or an emergence mechanism, and it is not a quality mechanism.** Most published human-AI teaming work conflates the three, and a design justified by one while delivering another will not survive its first measurement.

### 8.2 How the quality claim smuggles itself back in

The refutation of the quality claim does not remove the human, because accountability and emergence remain. And that is the opening. The smuggling happens in four moves, each individually reasonable:

1. A human is retained for accountability — legitimate, correct.
2. It is observed that a signatory should understand what they are signing — intuitive, and where the error enters.
3. Understanding is operationalised as inspection: a review queue, a diff, an approval step.
4. The inspection step is now on the execution path, blocking, and injecting human judgement into technical decisions.

The system has arrived at HITL by a route that never mentioned quality, and every harm mechanism in §7.4 is now live, imported under a legitimacy justification. This is the most common design failure the paper predicts, and it is invisible from inside because each step follows from the last.

**The break is at step 3.** Accountability requires that a party be answerable, that they had authority to prevent or reverse, that records exist, and that they *chose* to accept the risk. It does not require that they have personally verified the work. This is ordinary in institutions: an executive signs financial statements they did not compute; a licensing authority accepts an assurance case it did not construct; a captain is responsible for a vessel whose engine they cannot inspect. **A signature does not require reading the diff, and pretending it does is how the quality claim smuggles itself back in.**

What accountability *does* require is buildable and boundable:

- an identified party with the standing to be sanctioned;
- authority to have refused, and authority to reverse afterwards — real, fast, unilateral;
- a record of what was decided, by what derivation, on what evidence;
- **an artefact adequate for an informed acceptance of risk** — which is a statement of what is being accepted and on what basis, not a reconstruction of the work.

The last is the honest weak point, and §6.4 poses it as an open design question rather than claiming it solved. If no such artefact can be built, accountability degenerates either into an unread signature — which launders liability while providing nothing — or back into review, with all six harm mechanisms. The paper does not know which, and AF10 is where it finds out.

### 8.3 Accountability does not follow authorship

Responsibility must not collapse onto a nominal approver, and it must not evaporate because no human wrote the code. It should be allocated among organisations and natural persons according to authority, knowledge, control and legal duty. Vendors, deployers, executives, control designers, operators and assurance providers each bear distinct responsibilities. Removing the human from the quality path changes none of this — which is the point. **The accountability chain is undisturbed by the thesis; only the review queue is deleted.**

## 9. Counterarguments

These argue against the *current* thesis. Earlier revisions' counterarguments, which defended a gated and then an optional human, are superseded.

**"Net-negative" is an assertion, and the paper admits it is unmeasured.** Correct, and the paper's answer is structural: the claim is stated at full strength, U1 records that it is unmeasured, §11.1 specifies the study, and AF1 names the result that refutes it. A claim that specifies its own falsifier and admits it has not run it is doing more than a hedge that specifies nothing. The fair form of this objection is that the paper has not run the test — true, and the point of the agenda.

**The dated-measurement rule is unfalsifiable — every adverse finding is ruled stale.** The strongest objection, and it needs a real answer rather than a restatement. Three commitments make the rule a standard rather than an immunity. It **cuts both ways**: this paper claims no support from any favourable pre-2026 agent result, including the 55.8% productivity finding it cites only as history. It **admits human-factors evidence of any age** (§4.1, §7.4 M6), which is the rule applied consistently rather than conveniently — and note that this admits evidence which constrains the paper's own architecture, not only evidence that helps it. And it **has an expiry**: it requires that current measurements be obtainable, and §4.4 specifies nine. If they are not attempted, the rule degenerates into immunity and the paper should be read as unsupported. AF12 makes this explicit.

**Removing oversight removes safety.** Only if reversal is not real. The argument rests entirely on bounded privilege, independent assurance, observation and fast reversal, and it fails wherever any is absent — which is why release above a consequence band and risk acceptance remain gated, and why recovery authority is unconditional. The objection is correct for irreversible actions, and the model concedes them rather than arguing.

**The largest 2026 measurement of AI code review concludes human oversight remains critical.** True, stated in full at §4.6, and it is the strongest current reason to think this paper is wrong. The response is a construct argument that must be judged on its merits rather than accepted on assertion: the 278,790-conversation corpus measures 2025-to-early-2026 review bots commenting on diffs, with no research phase, no derived intent, no independent evaluator and no lifecycle ownership — the L2 configuration this paper argues against, in the role this paper says is wrong. Its adoption-gap finding is additionally exposed to the label-penalty bias (§4.7), since adoption is a human acceptance decision made with full knowledge of provenance. **Its complexity-inflation finding is not so exposed and is the sharpest specific defect in the scan.** If AF1's randomised replication reproduces complexity inflation on frontier-agent work with a research phase, the thesis fails and the correct response is to say so.

**GDPval refuted the strong claim in October 2025.** It did, on the best-designed instrument in existence, and §4.6 says so without hedging. Three facts define the current position: the refutation is 9.5 months old on a quantity with a 4-to-7-month doubling estimate; the contrary figure is a vendor number with no independent replication; and the independent instrument that could have replicated it dropped the human arm and became a model-versus-model Elo ladder. **The paper's claim is therefore that the question is open and the measurement is owed, not that the October result was wrong.** Anyone who wants to settle this can: the protocol exists and the missing component is a human arm.

**Even a worse reviewer catches *some* errors; some check beats none.** The most intuitive objection and the most misleading. It compares the loop against nothing, when the correct comparison is against **what the same resources buy in engineered assurance** (§6.3) — and §4.7 shows that asymmetric evaluator separation is a real, measured mechanism, not an aspiration. A review step that changes a small fraction of outcomes, imposes M2 replan cost on the rest, applies a known −6%-of-scale provenance penalty, and corrupts the preference model on every correction is not obviously better than no step. The objection also ignores that M3 is *negative-sum*: errors introduced across future runs may exceed errors caught in this one. Sign unknown; U7. And U10 records that the yield of the human final check has **never been measured by anyone**, which is remarkable for a practice this universal.

**This is a licence for unaccountable automation.** No, and §8.3 is the answer: the accountability chain is untouched. What is deleted is the review queue, which was never the thing that made anyone accountable — a fact demonstrated every time a rubber-stamped approval fails to protect anyone. The paper arguably makes accountability *harder* to fake, since a signature that cannot hide behind "I reviewed it" must be an explicit acceptance of stated risk.

**Mined intent inherits the biases of its corpora.** Agreed, and it is a real cost. Taste mining converges on category median; collective-wisdom mining launders popularity into authority. The defence is not that mining is unbiased but that its bias is *recorded and contestable*, where an informant's bias is invisible even to them. Whether recorded bias beats invisible bias is U4, unmeasured, and the objection stands until it runs.

**The corpus is a poisoning surface that an informant is not.** Correct and largely unaddressed. Skill registries and community corpora are attacker-reachable, and derived intent makes them an input to the highest-leverage object in the system — the injection threat of §4.5 relocated from execution to intent, where it is durable. Provenance requirements on mined entries are necessary and not yet specified.

**Multiple agents produce correlated confidence.** Agreed unless independence is engineered and measured. Untouched by the strong claim: a more capable model correlates with itself just as thoroughly, and §6.3's obligation is not discharged by agent count.

**Normative and technical decisions cannot be cleanly separated.** Agreed, and it is the load-bearing weakness of §8. If flagging normative entries fails, the ratification surface expands to the whole object and the review queue returns through §8.2's step 3. The paper's position is that the separation is worth attempting because the alternative concedes the whole argument without an argument.

**Agent speed outruns governance.** Correct, and an argument *against* human approval rather than for it. Approval at machine speed is theatre; bounded permissions, automatic suspension, staged rollout and independent recovery operate at that speed.

**Conventional human-led delivery may simply be better.** The empirical comparator, and AF4 is where the paper loses if it is. Named so it is not treated as answered.

## 10. Scope and limitations

This paper does not establish: that Mythos-class models are at general-intelligence level for software delivery — it *claims* it and specifies the tests; that human intervention is net-negative — it claims it and specifies the test; legal compliance in any jurisdiction; universal economic advantage; safety in high-consequence domains; that mined intent is superior to elicited intent; that peer-agent review achieves independence; that an accountability artefact adequate for informed risk acceptance can be built; or any autonomy timeline.

**A citation hazard this paper obeys and future revisions must.** The 2026 benchmark-aggregator layer republishes leaderboard figures that do not reconcile with each other — the same model family appears at 64.3%, 80.9% and 96% on the same benchmark in sources dated within three months. No figure from that layer is cited here. Related, and more important: **SWE-bench Verified, Terminal-Bench 2, Aider polyglot and SWE-Lancer have no human baseline.** They measure whether a model passes tests a human already wrote, not whether it beats a human. None of them can support or refute this paper's claims, and none is cited as if it could.

Its sources are purposive, not systematic. Its model-capability citations are explicitly historical and carry no current inferential weight. Its human-factors citations are old by design, admitted under the asymmetry argument of §4.1, and two of them are owed verification against the admissibility ledger. Its strongest new claims — §6.1 mined intent, §7.2 the HITL/HOTL ordering, §7.4 the six mechanisms, §8.2 the smuggling route — currently rest on argument and on the absence of contrary current measurement, which is weaker footing than evidence and is labelled as such throughout.

**Absence of a current adverse measurement is not evidence of absence.** It is a statement about the state of the field, and the response is to specify the measurement rather than assume the answer in either direction. The paper's thesis is stronger than its evidence, and it says so here rather than hoping the reader does not notice.

**Three specific concessions, recorded so they are not lost in the argument.** The strong claim was falsified on an independent blind instrument in October 2025 and the contrary figure is an unreplicated vendor number (§4.6). The largest current measurement of AI code review concludes human oversight remains critical, and its complexity-inflation finding is not explained away by grader bias (§4.6). And the only randomised 2026 evidence on developer throughput — METR's uplift update of 2026-02-24, which reversed its own 2025 finding of a 19% slowdown into an 18% speedup for the original cohort — has confidence intervals crossing zero in both cohorts, lost 30–50% of tasks to participant self-selection, and is characterised by its own authors as *"very weak evidence."* It is cited here for the *direction* of the reversal and for the fact that the widely-quoted slowdown figure describes February-to-June 2025 tooling and was superseded by its own authors. It is not cited as support, because it does not support anything.

**One asymmetry is claimed and should be scrutinised as the paper's most contestable inferential move.** §4.8 argues that missing evidence is not neutral because the measuring instrument is known to read low for one side. That is an argument from a measured bias in human graders, not from optimism, but it is still an inference from an absence and a reader is entitled to reject it. If it is rejected, the untested dimensions revert to genuinely open, and the paper's position on them becomes "unknown" rather than "unearned default" — which weakens §4.8 without touching §7's mechanisms.

## 11. Evaluation and provisional rejection agenda

### 11.1 The discriminating experiment

This is the primary study and the paper stands or falls on it.

**Design.** Same seed. Same agent team, same harness, same model, same tool authority. Random assignment across arms. Task classes stratified by novelty, consequence and reversibility, and pre-registered.

**Three specifications that are routinely fudged and must not be here.**

*Blind grading.* Graders must not know which arm produced a deliverable. §4.7 fixes the cost of getting this wrong at roughly 6% of scale, concentrated under exactly the careful processing an expert grader applies. A non-blind comparison measures the label as much as the artifact.

*Matched money, not matched time.* Throughput is already settled and uncontested — models perform professional tasks on the order of 100× faster and at a fraction of the cost, and nobody has published a counter-claim. A time-matched comparison silently concedes that dimension and then tests something else. Money is the fair axis.

*Best available instrument on both sides.* A competent 2026 harness for the agent arm; professional tools and unhurried time for the human arm. Comparing a bare model against a tooled human tests the harness, not the claim — and §4.7 shows the harness alone is worth +5 to +10 percentage points.

**Arms.**

| Arm | Human position |
|---|---|
| A0 | No human intervention. Disclosure only. Accountability signature without inspection. |
| A1 | HITL — blocking approval at option selection and before release. |
| A2 | HOTL — monitoring, may intervene at any time, does not block. |
| A3 | Human-led delivery with agent assistance (the conventional comparator). |

**Primary outcomes.** Output quality by provenance-blinded expert rating; wall-clock time to delivery; downstream defect rate over a pre-declared observation window.

**Secondary outcomes.** Escaped security findings, rollback frequency, recovery time, intervention change-rate (§7.4 M4 — the fraction of interventions that altered the outcome at all), total labour and compute, variance, severe-tail events, and decisions per human-minute.

**Blinding and its limits.** Raters must be blinded to arm. Participants cannot be, which is a genuine and unfixable threat to validity: an intervener who knows the thesis may intervene differently. Pre-registering intervention policy rather than leaving it to discretion partially mitigates this and should be stated as a limitation regardless.

**The refuting result, named in advance:** *human-intervened arms (A1 or A2) beating A0 on output quality at acceptable latency cost.* If that is what the data shows, the thesis of this paper is false, and the correct response is to say so rather than to reclassify the finding as a harness artefact.

**Also refuting, less dramatically:** A0 and A1 statistically indistinguishable on quality. That would make the human neutral rather than harmful, returning the paper to revision 2's "optional" position, which revision 3 explicitly claims is too weak.

### 11.2 Mechanism decomposition

The headline result does not identify *why*. Additional arms isolate the mechanisms:

- **M1 (quality import):** substitute a human decision for the agent's at a single point, hold everything else constant, and measure the outcome delta. Isolates decision quality from disruption.
- **M2 (plan destruction):** deliver the *same* decision the agent had already made, mid-flight, as an intervention. Any cost observed is pure disruption, since the content is identical. This is the cleanest single measurement in the programme.
- **M3 (signal corruption):** longitudinal. Track derived-taste accuracy on held-out artefacts across runs, in a stream that admits human corrections versus one that does not. This is the compounding mechanism and needs the longest observation window.
- **M4 (latency without quality):** intervention change-rate, reported as a first-class metric.
- **M5 (bottleneck):** vary available agent capacity with human capacity fixed; measure throughput saturation.
- **M6 (complacency):** vary monitoring duty cycle; measure detection rate of seeded defects as idle time increases. This one is *expected* to reproduce the classical automation finding, and failure to reproduce it would be interesting in its own right.

### 11.3 Provisional rejection criteria

Not yet preregistered falsifiers. Risk-adjusted loss, meaningful comprehension, taste quality and assurance independence each require task-specific metrics, minimum effect sizes, observation periods, severe-tail rules and decision thresholds before any study begins. Every criterion is stated so this paper can lose.

- **AF1 — The net-negative thesis (primary).** Reject if A1 or A2 beats A0 on output quality at acceptable latency cost. Weaken to "optional" if A0 and A1 are indistinguishable. **Also reject** if a randomised replication of the 2026 code-review finding (§4.6) reproduces complexity inflation and the adoption gap on frontier-agent-authored work produced with a research phase and an independent evaluator. That is the construct argument of §4.6 being tested rather than asserted, and the paper has committed to it.
- **AF2 — The strong claim, engineering.** Reject for a task class if matched blind expert evaluation ranks human-led architecture, code quality, security posture, maintainability or recovery above agent-led on the same brief. *Ties count against the strong form.*
- **AF3 — The strong claim, taste.** Reject if provenance-blinded forced-choice studies rank human-authored artefacts above model-authored ones in the stated population.
- **AF4 — Comparative delivery outcome.** Reject wherever matched agent-first systems are worse than A3 on quality, security, maintainability, recovery, total cost, or effective control.
- **AF5 — Mined intent.** Reject §6.1 if derived intent diverges from later revealed stakeholder preference more than elicited intent, on held-out cases under a common rubric.
- **AF6 — HITL/HOTL ordering.** Reject §7.2 if late on-the-loop intervention costs *less* than early in-the-loop intervention; the paper's model of intervention cost would then be wrong.
- **AF7 — Authority decomposition.** Weaken §5 if scalar autonomy controls match safety and operability with lower complexity.
- **AF8 — Nested assurance.** Weaken §7.1 if gains vanish after controlling for compute, tests and tools, or if correlated failure dominates.
- **AF9 — Whole-lifecycle scope.** Weaken §7.1 if phase-handed agent teams match or beat whole-lifecycle teams.
- **AF10 — The accountability artefact.** Reject §8.2 if no artefact can be constructed that supports informed risk acceptance without inspection of the work. Accountability would then genuinely require review, and the smuggling route of §8.2 would be a legitimate path rather than an error.
- **AF11 — Signal corruption.** Reject §7.4 M3 if admitting human corrections does not measurably degrade derived-taste accuracy over time — or strengthen sharply if it does, since M3 is the compounding mechanism.
- **AF12 — Emergence.** Reject §8.1's residual if, in domains characterised as emergence-heavy, outcomes with sparse human participation are indistinguishable from outcomes with none. Emergence would then be a capability claim too, leaving accountability as the sole residual.
- **AF13 — The dated-measurement rule itself.** Reject the rule if 2026 measurements, once gathered, systematically reproduce the assistant-era findings the paper set aside. That would show the exclusions were motivated rather than principled and would discredit the method independently of the conclusions.
- **AF14 — The strong claim on its own best instrument.** Reject if an independent, blind, human-comparator re-run of GDPval at 2026 capability puts human experts ahead of frontier models on win-or-tie. The October 2025 measurement did exactly that; the only contrary figure is an unreplicated vendor number; and the independent instrument dropped the human arm (§4.6). **The paper's claim is that the question is open, and AF14 is the commitment to abide by the answer.** Restoring the human arm to GDPval-AA is the single highest-value experiment in this agenda.
- **AF15 — The final check.** Reject §8's claim that accountability need not involve inspection if, in U10's seeded-defect study, a human final-checker at a fixed time budget detects materially more than an adversarial agent reviewer at matched cost. The check would then be a quality gate after all, and §8.2's "smuggling" would be a correct inference rather than an error.

## 12. Conclusion

The proposition is stated at full strength. Current frontier models are at general-intelligence level for software delivery; the unit of their autonomy is the whole lifecycle; intent is theirs to derive rather than the human's to supply; and human-in-the-loop and human-on-the-loop are not merely unnecessary but net-negative — six separable mechanisms of harm, of which one, signal corruption, compounds across runs rather than staying local.

What survives is accountability and emergence, and neither is a quality argument. Accountability should be built as accountability: a named party, real authority to refuse and reverse, a record, and an artefact adequate for informed acceptance of risk. It should not be built as a review queue, because a signature does not require reading the diff — and the pretence that it does is the single route by which a refuted quality claim re-enters a design that had correctly rejected it.

A thesis this strong is worthless as a slogan. Its value is as a proposition with a stated falsifier: same seed, same agent team, arms with and without human intervention, blind grading, matched money, best instrument on both sides, measured on output quality, wall-clock and downstream defect rate. If the intervened arms win on quality at acceptable latency, this paper is wrong.

The current evidence does not settle it, and the paper's account of that evidence is deliberately unflattering to itself. Machine-designed harnesses beat human-designed ones in a dated blind comparison, and the human grader is a measurably biased instrument whose bias grows with care — both support the thesis. The largest 2026 study of AI code review concludes that human oversight remains critical, and the last independent blind comparison of professional deliverables put human experts ahead — both cut against it. On architecture, on design taste, and on judgment prediction the experiment has never been run at all, and the missing human arm is in most cases the *only* missing component: the rubrics, the voter pools and the Elo machinery already exist.

That is the state of the field, and it is not a reason to keep a human in the loop by default. It is a reason to run four cheap experiments — restore GDPval's human arm, add a human-designer arm to Design Arena, add practising architects to R2ABench, and seed defects into a finished deliverable to find out whether the final check catches anything. Producing those measurements, rather than continuing to argue from measurements of systems that no longer exist, is the work.
