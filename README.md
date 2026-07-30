# Agent-NextGen SDLC

> A public research repository on software delivery when agent teams own the whole lifecycle — and on the claim that putting a human in the quality path makes the output worse.

**Repository status:** Research in progress
**Publication status:** Working papers, not peer reviewed
**Intended audience:** Researchers, technical leaders, safety and security practitioners, and teams studying agent-led software delivery

## Thesis

> **Human-in-the-loop and human-on-the-loop are net-negative for SDLC work.**
>
> On taste and on engineering, frontier models are better than humans. The human is subjective and faulty at best. Inserting one into the quality path does not add a check — it adds noise, latency, a bottleneck and a corrupted learning signal.
>
> **What survives is accountability and emergence. Neither is a quality argument.**

The repository's organising instrument is a **sophistication ladder** for human-AI teaming, and the ladder is the thing this project exists to develop. It rates an arrangement by how far it treats the AI as an adaptive teammate rather than a tool or a fixed assistant.

| Level | Name | Core characteristics |
|---|---|---|
| **L1** | Tool / Command | AI executes discrete instructions. No shared goals or ongoing coordination |
| **L2** | Assistant | AI suggests, drafts, prepares. Human drives direction and acceptance. Low interdependence |
| **L3** | Static Collaborator | Defined roles, sequential/reciprocal interdependence, fixed allocation, human holds final authority |
| **L4** | Adaptive Teammate | Dynamic role/task allocation, shared situation awareness, trust calibration, backup behaviours, on-demand escalation. Autonomy adapts to context |
| **L5** | Symbiotic / Joint Cognitive System | Tight coupling, continuous co-adaptation, evolving shared mental models, multi-agent + multi-human, background preference/taste refinement. Human sparse but constitutive |
| **L6** | Emergent Collective (aspirational) | Targets and strategies emerge from the interaction itself. Sparse human grounding for values, accountability, novel emergence |

**The rule that governs the level to operate at:** *the right level is the highest at which shared awareness, dynamic allocation, and calibrated trust remain reliable — not the highest theoretical label.*

**A second axis the ladder was missing.** If human coupling in the quality path is net-negative, a scale whose top rung is defined by richer human coupling measures harm at the top. The resolution is that the sophisticated properties — dynamic allocation, shared awareness, trust calibration, backup behaviour, co-adaptation — do not require the second party to be a person. Tight coupling remains the aspiration; tight coupling to a person does not. So the two things are separated:

- **Axis A — teaming sophistication.** L1 … L6. How adaptive the joint system is, coupling to other agents, to evidence and to the world.
- **Axis B — human coupling in the quality path.** **Q3** human-in-the-loop, blocking · **Q2** human-on-the-loop, late intervention · **Q1** elective, non-blocking, typed · **Q0** none, with a human on the accountability path.

**Quality is claimed to be monotone decreasing in axis B.** The target is high A at Q0. A system's placement is reported as a pair — *L4, Q3* — and reporting A alone is the error nearly every product makes when it claims a level.

**Operating point, July 2026:** L4 by default, L5 where harness, observability and feedback are strong; Q0 wherever an accountability owner and a signature record exist. **By early 2027:** L5 by default with early L6 experiments, at Q0.

## What this repository is doing

Three things, in order of how much they matter.

1. **Making the ladder placeable.** Twelve discriminating tests — observable, runnable checks — so a reader can place a real system instead of accepting its self-description. Most systems claiming L4 test as L2 with a multi-agent diagram, and the tests say which observations reveal that.
2. **Stating the net-negative thesis at full strength and specifying what would refute it.** Matched arms differing only in axis B, blind to source, matched money rather than matched time, best instrument on both sides, measured on downstream defects, incidents, complexity growth, wall-clock and human-minutes. **That experiment has never been run by anyone.** Naming the refuting result is what separates this from advocacy.
**Prior art, conceded up front:** the six-rung sequence is not original — five-level collaborative-AI hierarchies ending in a creative or synergistic rung were published in 2023 and again in 2026. What is new is the set of discriminating tests, the harness-synthesis criterion, and the composition of quality, accountability and emergence into the ladder itself. Section 13 of the ladder paper states this in detail and dates the synthesis honestly.

3. **Separating three things the human-AI teaming literature routinely bundles** — quality, accountability, emergence. If the model is better at taste and engineering, human-in-the-loop is an accountability mechanism and an emergence mechanism, and as a quality mechanism it is negative. That separation is the repository's contribution, and it changes what every human touchpoint should be built to do.

**The unit of autonomy is the whole SDLC** — discovery, architecture, build, test, security, release, operations, evolution — not a task inside it. A system that researches requirements but is handed an architecture is L2 wearing an L4 badge.

## Standing rules

These bind every paper here and every contribution.

**R1 — Capability is asserted at AGI level for SDLC work.** Mythos-class frontier models are treated as already there: not approaching it, not for some task classes. No paper writes *"when models become capable enough."* Any narrow limitation asserted must be carried by a **dated 2026 measurement** — not by a prior, not by intuition.

**R2 — No anchoring on dated limitation literature.** Findings on hallucination, reasoning failure, code quality, taste deficits or "AI slop" measured on earlier model generations **are not evidence about current systems.** Bounding a 2026 system with a 2024 measurement is the same category error as bounding it with a 2011 one. Such work is citable as explicitly dated history of the field and never as a live constraint. Where a current limitation is claimed and no current measurement exists, the phrase is **"unmeasured on current models"** — and unmeasured is an opportunity to run the measurement, never grounds for inserting a human.

**R3 — Name the harness.** Where a system underperforms, the explanation names the harness — scaffold, actor roster, interface, memory, status surface, permission model, verification strategy, research habit — or cites a dated 2026 measurement. Agents that go wrong are usually agents that did not research before working, and a habit lives in the harness. The measured form of that remedy matters: harness gains concentrate in tools, middleware and memory, and *factual harness structure transfers while prose-level strategy does not* — so the research habit has to be a component with tools, an emitted artifact and a gate, not a sentence in a prompt.

**R4 — Where a human appears, name which of the three reasons.** Complementarity, normative/developmental, or emergence. Complementarity requires a dated 2026 measurement in the specific context or the touchpoint is deleted. No "humans remain indispensable" boilerplate appears in this repository.

## Papers

| Paper | Central question | Status |
|---|---|---|
| **[The Sophistication Ladder, and Why Human-in-the-Loop Is Net-Negative](./papers/sophistication-ladder.md)** | What level should a human-AI arrangement operate at, how do you place a real system on the ladder, and what does the top of the scale measure once coupling to a person is a quality disbenefit? | `WORKING DRAFT` |
| **[The Mining Architecture](./papers/the-mining-architecture.md)** | What machine takes a one-line seed, synthesises its own harness, and returns priced options? | `WORKING DRAFT` |
| **[Agent-First, Human-Second](./papers/agent-first-human-second.md)** | What operating model follows when agent teams own the lifecycle and the human holds accountability rather than quality? | `WORKING DRAFT` — revision 3 |
| **[Beyond the Specification](./papers/beyond-the-specification.md)** | When is a human-authored specification not merely a bottleneck but a defect-injection point? | `WORKING DRAFT` — revision 3 |

The ladder paper argues *what level to operate at*. The mining paper specifies *the machine that gets there*. Earlier revisions of the other two argued an agent-first title from a human-source premise — humans establishing intent, constraints and values, with living intent human-authored — which tests as L2–L3 at Q3 on the ladder's own instrument. That framing is superseded. Superseded positions are retained as a dated research record rather than deleted.

## The evidence, stated honestly

The [capability scan of 2026-07-30](./research/2026-07-30-mining-and-capability-scan.md) is the empirical base, with source grades — **[P]** primary, **[V]** vendor-unreplicated, **[S]** secondary, **[X]** snippet-only — carried through into the papers rather than flattened.

**Settled.** Harness and scaffold engineering: an evolved harness reached 77.0% pass@1 on Terminal-Bench 2 against a human-designed harness at 71.9%, beating three human-designed harnesses, dated April–May 2026 [P]. This is the best-evidenced instance of the repository's claim anywhere, and it is about engineering the thing that engineers. Throughput and cost per deliverable: uncontested. Corpus breadth: undisputed, and correctly uncited.

**Also settled, and cutting a direction people do not expect.** Human graders are a biased instrument, and the bias runs against the machine: identical artifacts score −0.424 on a 7-point scale when labelled AI-generated, with the penalty four times larger under deliberative processing than under cognitive load (2026-06-03) [P]. The more carefully a human reviews, the larger the bias term.

**Contested and weak.** Randomised developer-throughput evidence contradicts itself across nine months — a 19% slowdown measured in 2025 became an 18% speedup measured into 2026, both confidence intervals crossing zero, the authors calling it *"very weak evidence"* [P]. The most-cited number in this debate describes 2025 tooling and was superseded by its own authors.

**Against the thesis, and reported at full strength — the hardest fact first.** A 2026 frontier-model experiment (GPT-5, replicated on Claude Opus 4.5 and Gemini 3 Pro, 737 participants) found that across 15 rounds of iterative refinement, human-led guidance *improves* while AI-led guidance *degrades*, with a large effect by the final round [P], and that AI evaluators could not discriminate human-led from AI-led output where human evaluators clearly could. Its harness was fixed and minimal, its target was supplied rather than emergent, and its failure mechanism looks like a scaffolding failure — so it is evidence for the harness argument and against naive AI-led loops simultaneously. The repository states both halves, and treats the study's own design as a pre-specified falsification test it owes.

**Also against the thesis.** The largest and freshest human-versus-AI comparison available — 278,790 code review conversations across 300 projects, March 2026 [P] — finds AI suggestions adopted at lower rates, over half of the unadopted ones incorrect or superseded, and **adopted AI suggestions producing significantly larger increases in code complexity and size.** Complexity inflation is measured from the merged code rather than from reviewer preference, so the grader-bias argument does not touch it. The repository has no answer to it; it has an experiment.

**Not demonstrated.** On general professional deliverables, the last *independent* blind expert comparison was October 2025, and human deliverables were preferred 52.4% of the time. The figure that would establish the claim is a vendor number from March 2026 with no independent replication, and the independent instrument that could have replicated it dropped the human arm and switched to an LLM judge.

**Never measured at all.** Software architecture. Production UI and design. Debugging with a human baseline. Taste inference. Judgment inference. Long-horizon work beyond eight hours at 2026 capability — the canonical *"humans win past eight hours"* result is 20 months old and its models are two generations dead. And the yield of a human final check, which this repository's own operating model leans on.

**How to read the never-measured column.** Not as neutral ground on which the human keeps the benefit of the doubt. The only measuring device available is known to read low for one side. That does not make the strong claim true — it makes *"we haven't measured it, so keep the human"* an unsupported position rather than a cautious one.

## Scope

**In scope:** the ladder and its discriminating tests; harness synthesis and the five mining classes (taste, judgment, skill, harness, collective-wisdom); lifecycle-scoped agent autonomy; option-set generation as an engineering discipline; accountability design — signatures, residual-risk ownership, evidence records; trust calibration, containment, reversibility; the measurement programme in the papers' "what is owed" sections.

**Out of scope.** This repository is not a claim that any shipped product implements the arrangement it describes — the papers' own placements say that none does. It is not a production-readiness certification, a safety or governance standard, a substitute for legal, security or domain review, or a forecast with a guaranteed timeline. It is not an argument that accountability can be removed: the human on the accountability path is load-bearing and the papers specify how to design that role. Forward-looking passages are labelled `EXTRAPOLATION` and are not descriptions of the present.

## Research principles

**1. Label claims by epistemic status.** A plausible claim is not evidence because it fits the thesis.

**2. Date every measurement, and treat age as a finding.** In a field whose capability doubles on a months-long cycle, the age of the most recent measurement is itself information. Every empirical claim carries its date, and a claim whose supporting measurement predates the systems under discussion is reported as history, not as a constraint.

**3. Prefer traceable sources, and grade them.** Primary, vendor-unreplicated, secondary and snippet-only are different things and are marked differently. The 2026 benchmark-aggregator layer republishes irreconcilable numbers for the same model within months; anything from it is secondary and is not quotable as a finding.

**4. Bound every empirical claim.** Task class, model, system, evaluation method, date, sample, environment, limitations. Performance on a benchmark does not establish general engineering autonomy — and a benchmark with no human arm cannot settle a question about humans, however impressive its numbers.

**5. Separate harness from model.** A shortfall is attributed to the scaffold, interface, memory, status surface or research habit unless a dated measurement attributes it to the model. R1 and R3 make this binding rather than advisory.

**6. Make propositions contestable.** Strong claims identify what would falsify them, and the falsifier is specified precisely enough to run — including the estimand, the comparator, the blinding, and the budget each side gets.

**7. Steelman the opposition, and publish the evidence against yourself first.** The strongest contrary result gets stated at full strength before its limitations are discussed, not after.

**8. Separate quality, accountability and emergence.** These are three different justifications for a human touchpoint and they have three different designs. Conflating them is the specific error this repository was built to correct.

**9. Treat security and governance as architectural.** Agent authority, credentials, data access, deployment permissions, rollback, logging, isolation and escalation are part of the operating model. Runtime skill installation from public registries is a live capability with a live attack surface, and containment is an accountability-path control rather than a reason to reinsert a human into the quality path.

**10. Evaluate systems, not isolated model outputs.** The unit is agents, tools, memory, policies, environments, reviewers and recovery mechanisms together.

**11. Record negative results, contrary evidence and unresolved tensions.** The repository should become harder to agree with casually and easier to audit seriously.

## Epistemic labels

Applied to individual claims or passages, independently of a paper's publication status.

| Label | Use |
|---|---|
| `EVIDENCE` | Directly supported by inspectable material, no broader than its support, with its date and source grade |
| `INFORMED HYPOTHESIS` | Interpretation or causal account grounded in evidence or theory but not directly demonstrated; states the motivating evidence, the inference, the assumptions, and what would change it |
| `FRONTIER PROPOSITION` | Ambitious design or normative claim reaching beyond available evidence; identifies dependencies, hazards and a path to evaluation, and does not borrow the rhetorical authority of findings |
| `MEASUREMENT OWED` | Not established; the text declines to guess and instead specifies the measurement that would settle it, including estimand, population and comparator |
| `EXTRAPOLATION` | A deliberate statement about where the arrangement goes, reasoned from a stated mechanism rather than a trend line, marked so no reader mistakes it for the present |

**Rules for mixed claims.** Split a sentence when its parts have different status. Use the least certain applicable label when a passage cannot be split cleanly. A citation does not turn an inference into evidence, repetition does not promote a hypothesis, and vendor adoption is not outcome data. Normative claims identify whose values they encode. Unlabelled factual claims may be challenged and receive a label at review.

## Publication status labels

| Label | Meaning |
|---|---|
| `PLANNED` | Announced question or outline, no public draft |
| `WORKING DRAFT` | Arguments and structure under active development; claims may be incomplete or uncited |
| `EVIDENCE REVIEW` | Undergoing source verification, claim bounding and citation review |
| `OPEN FOR COMMENT` | Soliciting public technical and scholarly criticism |
| `PREPRINT` | Stable, citable version released; peer review not completed |
| `UNDER REVIEW` | Submitted to a journal, conference or formal review process |
| `PEER REVIEWED` | Passed an identified peer-review process; venue and version linked |
| `REVISED` | New version addresses substantive evidence or review findings |
| `SUPERSEDED` | Replaced by a newer paper or revision, which must be linked |
| `RETRACTED` | The authors no longer stand behind the central claims; the reason stays public |
| `ARCHIVED` | Work stopped, without implying the claims were validated or rejected |

A paper's status does not determine the truth of its claims.

## The measurement programme

The papers each end with a prioritised list of what they owe. The items that matter most, and that nobody has run:

1. **The axis-B experiment.** Matched arms at Q0, Q1, Q2 and Q3 — same seed, same agent team, same harness — measured on downstream defect rate, incident rate, complexity growth, wall-clock and human-minutes. The central claim of the repository.
2. **Re-run the published AI-led-guidance experiment with a synthesised harness** — research stage, transferable refinement strategy, externally-authored evaluator, debate between candidates — and test whether its negative across-round slope reverses. A human baseline already exists and the design is pre-specified. The cheapest direct falsification test the repository has.
3. **The yield of the human final check.** Inject graded defects into a finished deliverable; measure human detection rate at a fixed time budget against an adversarial agent reviewer at matched cost. If human detection is at or below the agent's, the final check is an accountability ritual rather than a quality gate.
4. **Architecture and design head-to-heads.** Both are one missing arm away from existing: an architecture benchmark with 68 projects, a rubric and a failure taxonomy but no practising architect; a design-preference infrastructure with the protocol, the voters and the Elo machinery across 190+ countries but no human designer.
5. **Taste-mining and judgment-mining accuracy,** against two baselines — majority class, and a colleague who knows the person.
6. **Independent application of the twelve tests** to a sample of named systems, two raters, inter-rater agreement reported.

A methodological consequence of the thesis, stated rather than finessed: if humans are faulty judges of taste and engineering, then human-rated quality is a compromised primary endpoint. Primary endpoints must be behavioural and outcome-based; human preference ratings are secondary and explicitly flagged.

## Contribution policy

Contributions are welcome when they improve accuracy, contestability or empirical grounding. The most valuable contribution to this repository is **a dated 2026 measurement**, in either direction.

Especially wanted: results from any of the experiments above; primary sources and better citations; contrary findings and failed replications; corrections to overstated or poorly bounded claims; stronger versions of competing arguments; operational case studies with disclosed methods; security and failure-mode analysis of runtime skill installation and self-scaffolding; and placements of named systems on the two axes with the observations that decided them.

**Requirements.** Identify the paper, section and claim addressed. Distinguish evidence from interpretation. Provide a stable source or reproducible method. State limitations and conflicts of interest. Use the labels consistently. Preserve contrary evidence rather than editing it away. Disclose substantial use of generative systems where it affects provenance or verification.

**Citation standard.** Do not submit fabricated, inferred or unverified citations. Where a source cannot be verified, use `[SOURCE NEEDED: describe the exact claim requiring support]`.

**Critique standard.** Attack the ideas as hard as you like. Do not misrepresent sources, invent consensus, conceal counterevidence, or substitute abuse for analysis. A strong critique defines its target precisely, distinguishes its variants, cites primary sources, presents the strongest defence, identifies boundary conditions, and states what would change the critic's conclusion.

**Maintainers may decline** contributions that present marketing as research, assert empirically without inspectable support, collapse current capability into future propositions, cite sources that do not support the claim, rely on benchmark results without describing their limits, expose sensitive information, or advocate consequential autonomy without addressing authority, containment, rollback and accountability.

## Risks this thesis must confront

The repository is future-looking by design, and some propositions may prove premature, infeasible, unsafe or institutionally unacceptable. Agent-led delivery creates risks a conventional SDLC model does not address:

- correlated failures across cooperating agents, and common-mode failure when "independent" review is the same model invoked twice;
- rapid propagation of a mistaken assumption through a lifecycle nobody paused;
- credential and tool misuse, and prompt injection through content the system was told to research;
- supply-chain compromise of skills installed at runtime from public registries;
- deceptive or incomplete assurance artifacts, including an evidence record that is easier to satisfy than the property it stands for;
- accountability gaps when the signature is fast and the system is opaque;
- complexity and maintainability debt accumulating faster than anyone reads it — the one risk with fresh evidence behind it;
- security failures unfolding faster than human response;
- optimisation against incomplete or contested intent.

Capability without bounded authority, containment and runtime assurance is not a mature operating model. **Removing the human from the quality path raises the standard the evidence record has to meet, it does not lower it.**

## Research artifacts

- [Mining and capability scan, 2026-07-30](./research/2026-07-30-mining-and-capability-scan.md) — the empirical base for the strong claim and the five mining classes
- [The HAT literature and the sophistication ladder, 2026-07-30](./research/2026-hat-literature-and-the-ladder.md) — provenance audit of the frameworks the ladder leans on; issued ten corrections now applied in the ladder paper, including the withdrawal of a novelty claim
- [2026 evidence for autonomous SDLC](./research/2026-evidence-for-autonomous-sdlc.md)
- [Evidence admissibility ledger](./research/evidence-admissibility-ledger.md)
- [Preliminary evidence audit](./research/preliminary-evidence-audit.md)
- [Agent-First claim-to-source map](./research/claim-source-map-agent-first.md)
- [Beyond the Specification claim-to-source map](./research/claim-source-map-beyond-specification.md)
- [Adversarial review notes](./research/adversarial-review-notes.md)
- [Validation report](./research/validation-report.md)
- [2026-07-30 hostile-review battle artifacts — superseded context-incomplete run](./research/battles/2026-07-30-hostile-review/README.md)
- [2026-07-30 full-context five-CLI hostile-review redo](./research/battles/2026-07-30-full-context-redo/README.md)

`research/openalex-evidence.json` is preserved as a failed-retrieval record: every query returned HTTP 429 and it contains no works. It is not evidence.

Bibliographies and external links are added only after verification. Placeholders stay visibly marked rather than being replaced with plausible-looking citations.

## License and citation

`[LICENSE FORTHCOMING]`

`[REPOSITORY CITATION METADATA FORTHCOMING]`

Until a license is published, do not assume that repository contents may be redistributed or incorporated into other work.
