# Beyond the Specification

## A Boundary Critique of Prior Completeness as a Control Objective for Frontier Agent Teams

**Status:** `WORKING DRAFT — NOT PEER REVIEWED — CONCEPTUAL AND EVIDENCE REVIEW IN PROGRESS`
**Draft date:** 2026-07-31
**Evidence map:** [`../research/claim-source-map-beyond-specification.md`](../research/claim-source-map-beyond-specification.md)  
**Adversarial review:** [`../research/adversarial-review-notes.md`](../research/adversarial-review-notes.md)

**Source pinpoints:** [`../research/source-pinpoint-register.md`](../research/source-pinpoint-register.md)

**Doctrine corpus:** [`../research/complete-spec-doctrine-corpus.md`](../research/complete-spec-doctrine-corpus.md)

**Evaluation protocol:** [`../research/preregistration-evaluation-protocol.md`](../research/preregistration-evaluation-protocol.md)

## Abstract

This working paper critiques an analytic limiting case of specification-driven development: the doctrine that a sufficiently complete human-authored specification should precede and principally govern software execution. It adds a bounded alternative to repeated human elicitation: an autonomous mining fabric that collects authorized research, preference, context, constraint, code, risk, evaluation, telemetry, failure, and feedback evidence with provenance, uncertainty, privacy, and abstention controls. A purposive five-source primary/first-party doctrine corpus documents narrower positions: specifications may be authoritative artifacts from which implementation is generated, approved, regenerated, or judged. Within these five artifacts, none endorses frozen whole-system completeness before all investigation, and no peer-reviewed scholarly proponent is represented; the purposive search cannot establish what the wider field does or does not endorse. The paper does not reject requirements, contracts, invariants, tests, interface descriptions, policies, formal models, or certification evidence. It asks whether specification completeness remains a sound control objective when persistent agent teams can investigate alternatives, discover constraints, and respond to execution evidence. Requirements-engineering literature recognizes tacit, conflicting, and evolutionary knowledge, while formal-methods cases show that precise specifications can expose errors and establish selected properties under explicit assumptions. Bounded agent studies show execution feedback can improve action without demonstrating persistent autonomous organizations. Agent-era claims remain hypotheses. A linked operational protocol compares complete-spec, strong iterative/spec-anchored, and layered living governance using protected outcomes and severe-tail rules; task-specific numerical margins still require a timestamped Threshold Registry before confirmatory data collection.

## 1. The target is a doctrine, not every specification

A specification may be prose, a contract, an invariant, a model, a test, an interface description, a safety constraint, or an acceptance condition. Criticizing all of these together would be incoherent.

The target here is narrow. The first definition remains an **analytic limiting case**, not a doctrine the [source corpus](../research/complete-spec-doctrine-corpus.md) shows a representative modern school to endorse:

> **Strong complete-spec doctrine:** humans can and should create a sufficiently complete governing representation before execution, and that representation should remain the primary controller of adaptive delivery. “Sufficiently complete” and “primary controller” still require operational definitions and direct endorsement evidence before this limiting case can be attributed to actual methods.

The corpus does support a related, attributable doctrine:

> **Specification-as-primary-controller doctrine:** the specification should remain the authoritative artifact from which implementation is generated, regenerated, approved, or judged, even though the specification may evolve through controlled feedback.

GitHub Spec Kit advocates specification-as-source while explicitly permitting exploration and feedback. Tessl supplies the strongest prior-approval example but permits updates and emergency exceptions. Allegro is a boundary source: it advocates strong living authority, rejects one-shot completeness, and reports that its practice is not yet full specification-as-source. Piskala defines and taxonomizes the radical endpoint rather than establishing practitioner endorsement. OMG MDA is a bounded historical standards precedent, not evidence of a modern whole-product school. These roles and positions are not interchangeable, and none licenses the stronger claim that all decision-relevant knowledge must be frozen before exploration.

> `INFORMED HYPOTHESIS` In persistent agent-led delivery, requiring humans to encode a sufficiently complete governing specification before execution may become a bottleneck or source of false confidence when decision-relevant knowledge emerges through implementation and operation.

> `FRONTIER PROPOSITION` The successor is not specification-free development but layered, traceable governance across living intent, executable constraints, technical models, constrained action, runtime evidence, and independent gates.

No verified primary source directly compares these operating models in persistent, repository-scale agent teams. The corpus establishes narrower doctrinal positions and boundaries, not a representative opponent, efficacy, or the paper's critique. The paper’s central agent-era inference is not `EVIDENCE`.

## 2. Research questions

1. Which practices are grouped under specification-driven development, and which one is criticized?
2. What decision-relevant knowledge can be represented before execution, and what emerges through investigation?
3. When does conformance predict acceptable behavior, and when does it create only an appearance of control?
4. Does human specification maintenance become a bottleneck as agent execution and parallelism increase?
5. When is divergence harmful drift and when is it justified learning?
6. Which forms—contracts, invariants, policies, interfaces, tests, safety constraints, or regulated artifacts—remain indispensable?
7. Does layered living governance produce better risk-adjusted outcomes than strong specification-first practice?
8. Where does specification-first remain superior?
9. Can autonomous mining reduce human specification bandwidth while preserving privacy, legitimate authority, semantic adequacy, and effective veto/recovery?

## 3. Taxonomy

**Spec-first.** A substantial specification precedes implementation.

**Spec-anchored.** A specification remains a principal coordination artifact but evolves with implementation.

**Specification-as-source.** Downstream artifacts are generated from or treated as subordinate to the specification.

**Formal specification.** A mathematically precise model used to state or reason about selected behavior or properties.

**Executable constraint.** A machine-checkable contract, invariant, test, policy, or acceptance condition.

**Completeness.** Not document length. Candidate dimensions include behavioral, interface, exception, decision, and traceability coverage. The paper cannot test its thesis until completeness has an operational measure.

**Discovery.** Decision-relevant information generated through prototyping, execution, testing, environmental inspection, or operation.

**Autonomous mining.** Authorized, provenance-preserving collection and analysis of decision-relevant evidence. It produces provisional hypotheses and decision packets; it does not itself authorize normative change.

**Drift.** A changed relationship among intent, blueprint, implementation, and evidence. Drift is not inherently illegitimate.

## 4. The strongest case for explicit artifacts and evolving specification control

The strongest defender does not insist on a frozen prose document. The general case is that explicit artifacts externalize intent, constrain unreliable generation, stabilize interfaces, preserve institutional memory, enable audit and testing, make disagreement visible, and support formal reasoning. The on-target comparator is stronger: an authoritative specification can evolve through controlled feedback while remaining the principal artifact from which implementation is generated, approved, regenerated, or judged. This `IS` condition—not only the analytic `CS` limiting case—is the principal empirical opponent of layered living governance.

> `EVIDENCE` Requirements engineering has long been described as interleaved, iterative, human-centered, and evolutionary rather than a one-time capture phase ([Nuseibeh and Easterbrook](https://doi.org/10.1145/336512.336523)).

> `EVIDENCE` Parnas and Clements argue both that real projects cannot follow a perfectly rational derivation from complete requirements and that reconstructing disciplined artifacts supports review, testing, transfer, and maintenance ([Parnas and Clements](https://doi.org/10.1109/TSE.1986.6312940)).

> `EVIDENCE` Design by Contract makes preconditions, postconditions, and invariants explicit at module boundaries ([Meyer](https://doi.org/10.1109/2.161279)).

> `EVIDENCE` The seL4 work established machine-checked refinement from an abstract specification to an 8,700-line C microkernel under stated assumptions and exclusions ([Klein et al.](https://doi.org/10.1145/1629575.1629596)).

> `EVIDENCE` AWS engineers reported that TLA+ model checking exposed subtle design defects in internally described distributed systems, although the report was first-party and did not model complete products ([Newcombe et al.](https://doi.org/10.1145/2699417)).

These examples defeat any categorical anti-specification thesis. Specifications are especially defensible where properties are stable and formalizable, consequences are severe, interfaces cross organizations, implementation is irreversible, runtime experimentation is unsafe, or assurance obligations demand explicit evidence.

## 5. Relevant knowledge may not exist ex ante

> `EVIDENCE` Commissioners may be unable to state everything they know or want; implementation reveals relevant facts; environments change; and designers must backtrack ([Parnas and Clements](https://doi.org/10.1109/TSE.1986.6312940)).

> `EVIDENCE` Stakeholder goals can be tacit, distributed, conflicting, and changed by introduction of the system itself ([Nuseibeh and Easterbrook](https://doi.org/10.1145/336512.336523)).

> `EVIDENCE` In a survey spanning 228 companies in ten countries, respondents frequently reported incomplete or hidden requirements, communication flaws, moving targets, and underspecification among practical requirements problems ([Méndez Fernández et al.](https://doi.org/10.1007/s10664-016-9451-7)).

These sources do not prove that agent investigation solves the problem. They establish that prior completeness is often difficult and that requirements work is evolutionary.

> `INFORMED HYPOTHESIS` Requiring apparent completeness before bounded investigation may force premature decisions, hide uncertainty, or make early ignorance authoritative.

The objection is avoidable negligence: good requirements work might have found the missing constraint. The hypothesis therefore requires classification of discoveries into genuinely emergent information, foreseeable omissions, and implementation mistakes.

## 6. Completeness can relocate ambiguity

More prose can surface ambiguity, but it can also encode multiple plausible interpretations without resolving them. A document may be complete in sections and still fail semantically.

> `INFORMED HYPOTHESIS` Beyond a task-dependent threshold, additions to a prose specification will exhibit diminishing returns unless they improve independently measured semantic agreement, behavioral coverage, or decision traceability.

The appropriate dependent variables are not pages or tokens. They are disagreement, rework, escaped defects, exception coverage, and outcome quality. This hypothesis weakens if increasing verified completeness consistently improves outcomes without disproportionate delay.

## 7. Human specification bandwidth may become a bottleneck

Bounded coding agents revise actions through interface and execution feedback ([SWE-agent](https://arxiv.org/abs/2405.15793v3)). Reflexion stores textual reflections across attempts on bounded tasks ([Shinn et al.](https://proceedings.neurips.cc/paper_files/paper/2023/file/1b44b878bb782e6954cd888628510e90-Paper-Conference.pdf)). AgentCoder is an unreviewed preprint evaluated on HumanEval and MBPP code snippets; it separates generated programmer, test-designer, and test-executor roles, but its generated tests are not independent assurance ([Huang et al.](https://arxiv.org/abs/2312.13010v3)).

> `EVIDENCE` These systems demonstrate different mechanisms of within-evaluation action revision or across-attempt textual memory on bounded tasks. They do not establish durable learning, organization-level knowledge revision, or independent assurance.

> `INFORMED HYPOTHESIS` If persistent agent teams investigate and execute technical alternatives faster than humans can maintain a comprehensive governing document, forcing humans to pre-decide every technical question may reduce throughput without increasing legitimate control.

This claim must include specification, review, correction, and incident costs. It fails if spec-centric teams scale with stable human effort and superior risk-adjusted outcomes.

### 7.1 Autonomous mining as a bounded discovery mechanism

The proposed alternative does not wait for humans to restate every discoverable fact. The [Autonomous Mining Control Plane](../research/autonomous-mining-control-plane.md) defines first-class research, taste/preference, user/context, problem/opportunity, requirement/constraint, codebase/architecture, risk, evaluation/oracle, telemetry/outcome, failure/incident, feedback/contradiction, and process miners. Each output carries provenance, authority or consent basis, freshness, confidence method, contradictions, sensitivity, allowed uses, and expiry.

> `EVIDENCE` Christiano et al. learned reward models from sparse pairwise human comparisons in bounded simulated tasks; this demonstrates one preference-learning mechanism, not reliable product taste or legitimate authority ([Christiano et al.](https://proceedings.neurips.cc/paper/2017/hash/d5e2c0adad503c91f91df240d0cd4e49-Abstract.html)).

> `EVIDENCE` SelectiveNet models a risk–coverage trade-off with an explicit reject option in bounded supervised tasks; it does not establish software-governance thresholds ([Geifman and El-Yaniv](https://proceedings.mlr.press/v97/geifman19a.html)).

> `EVIDENCE` Armstrong and Mindermann show that behavior does not generally identify a unique reward function separately from a planning algorithm; simplicity assumptions can prefer degenerate explanations. Behavioral evidence therefore cannot be treated as unambiguous intent ([Armstrong and Mindermann](https://proceedings.neurips.cc/paper_files/paper/2018/hash/d89a66c7c80a29b1bdbab0f2a1a94af8-Abstract.html)).

> `EVIDENCE` NIST AI RMF 1.0 recommends documented human–AI roles, external feedback, ongoing assessment, post-deployment monitoring, appeal, override, recovery, and change management. It is voluntary guidance and does not prescribe sparse-human mining ([NIST](https://doi.org/10.6028/NIST.AI.100-1)).

> `INFORMED HYPOTHESIS` A provenance-bearing mining fabric can reduce human specification and research effort when authorized evidence exists, calibrated abstention catches unresolved cases, and protected quality, privacy, security, authority, and recovery outcomes remain noninferior.

The hypothesis fails if mined preferences become covert profiling; if source manipulation or prompt injection controls action; if apparent confidence hides disagreement; if collection and curation exceed saved human effort; or if affected people cannot inspect, correct, appeal, or delete consequential inferences.

## 8. Conformance is not adequacy

Formal verification establishes correspondence to a model and selected properties under assumptions. It does not by itself establish that the model expresses every legitimate stakeholder goal or environmental fact. Conversely, observed runtime success samples visited conditions and cannot prove every universal or rare-event property.

> `INFORMED HYPOTHESIS` Formal conformance evidence and runtime observations answer partly different questions and have different limitations. This analytical synthesis requires a dedicated runtime-assurance source map before it can be promoted to `EVIDENCE`.

> `INFORMED HYPOTHESIS` Conformance plus independent runtime assurance will predict acceptable outcomes better than document conformance alone for uncertain, evolving systems.

This is not a claim that runtime verification replaces static specification. It is a layered assurance claim and needs comparative testing.

## 9. Drift requires classification

- **Unauthorized drift:** implementation violates an active constraint.
- **Epistemic revision:** evidence invalidates an assumption.
- **Intent revision:** an authorized institution changes goals or priorities.
- **Environmental drift:** operating conditions change.
- **Representation drift:** artifacts disagree without an authorized decision.

The strong complete-spec doctrine risks treating all divergence as failure. The opposite error treats every adaptation as learning. A legitimate process must distinguish the five and preserve authorization and rationale.

Runtime observations may motivate an intent-change proposal. They do not themselves authorize normative change.

## 10. Scaling across heterogeneous agent teams

Specifications can provide a shared coordination surface, stable boundaries, reproducibility, and inspectable intent. They can also produce divergent interpretations, stale local context, branch conflicts, duplicated investigation, and unclear authority when treated as a single oversized controller.

> `INFORMED HYPOTHESIS` A layered artifact system will coordinate heterogeneous agents better than one comprehensive prose specification when each layer has explicit semantics, versioning, authority, and reconciliation rules.

The hypothesis fails if the layered system becomes equally expensive, easier to manipulate, or more internally inconsistent.

## 11. Proposed layered alternative

1. **Living intent** controlled by legitimate authorities.
2. **Autonomous mining fabric** that gathers authorized research, preference, context, constraint, code, risk, evaluation, telemetry, failure, and feedback evidence before requesting human labor.
3. **Executable boundaries** where precision is possible: contracts, invariants, tests, policies, interfaces, and hazards.
4. **Living technical blueprint** recording architecture, assumptions, decisions, and uncertainty.
5. **Constrained action** through least privilege, sandboxes, staged change, selective abstention, and explicit escalation.
6. **Runtime assurance** from independent evaluation and operation.
7. **Traceable reconciliation** among sources, intent, blueprint, implementation, and evidence.
8. **Uncertainty and contradiction registers** that preserve unresolved questions instead of laundering them into confident prose.
9. **Versioned authority, consent, retention, and evidence histories** for accountability, correction, deletion, and recovery.

> `FRONTIER PROPOSITION` This layered model should replace comprehensive frozen prose as the default primary controller for uncertain, reversible, and observable agent work.

The proposal itself can become bureaucratic, drift-prone, or vulnerable to agent manipulation. It is not established consensus.

## 12. Retention rule

Up-front rigor should increase with:

- consequence and irreversibility;
- stable, formalizable hazards;
- distance between authority holder and executor;
- multi-party, supplier, procurement, or regulatory boundaries;
- compositional proof obligations;
- weak independent runtime evaluation;
- inability to contain or roll back failure.

Adaptive execution is more defensible when:

- goals and actions are cheaply reversible;
- privileges are scoped and environments isolated;
- uncertainty is surfaced;
- evaluators are independent from implementers;
- changes and evidence remain traceable;
- normative conflict and consequential change trigger explicit gates.

FAA AC 20-115D, for example, recognizes DO-178C and related supplements as acceptable but not exclusive means of compliance; this supports precision about applicability rather than blanket claims that standards are universally binding ([FAA](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-115D.pdf)).

## 13. Counterarguments

**The critique attacks a waterfall caricature.** It does if it targets requirements engineering generally or converts “source of truth” into “frozen before learning.” The linked corpus documents real specification-as-source, prior-approval, spec-anchored, taxonomic, and model-as-source positions, while also documenting their iteration and feedback provisions. The strong complete-spec doctrine therefore remains an analytic limiting case. The strongest real comparator is `IS`: an evolving, specification-anchored process whose principal artifact remains authoritative. Layered living governance has no novelty claim if blinded assessors cannot distinguish it from that practice.

**Agents need more specification, not less.** Often true. Unreliable agents benefit from stable interfaces, tests, safety constraints, and independent oracles. The dispute concerns concentration in a comprehensive human-authored ex ante controller, not the quantity of machine-checkable boundaries.

**Runtime evidence is too late.** Sometimes. Catastrophic, irreversible, or unobservable failures demand stronger prior assurance. The retention rule makes this a boundary condition.

**Living artifacts are specifications under another name.** Substantially true in the broad sense. The claimed distinction is distributed authority, explicit uncertainty, continuous reconciliation, and the absence of prior completeness as the central objective. If these cannot be operationally distinguished from strong evolving-spec practice, the novelty claim fails.

## 14. Limitations

This paper does not establish that specifications generally reduce quality; that SDD is uniform; that modern SDD requires frozen prior completeness; that runtime evidence replaces contracts or assurance cases; that adaptive agent teams are reliable; that agents can discover contested human values or infer product taste reliably; that mining private or behavioral data is generally legitimate; that regulated artifacts may be omitted; or that the proposed system is cheaper or safer. The literature map and doctrine corpus are purposive, not systematic. Agent evidence comes from bounded tasks and frequently depends on explicit tests or evaluators.

## 15. Operational evaluation and rejection agenda

The [operational protocol](../research/preregistration-evaluation-protocol.md) defines `CS`, `IS`, and `LG`; mining-enabled and mining-disabled treatments; verified completeness dimensions; professional/system populations; T1–T4 strata; discovery adjudication; formulas; protected-outcome noninferiority gates; randomization, observation, severe-tail suspension, and BS1–BS7 decisions. Because numerical margins and samples are not frozen, this is an operational template, not a completed empirical preregistration.

- **BS1 — Prior completeness:** weaken if increasing verified completeness consistently improves risk-adjusted outcomes without disproportionate delay.
- **BS2 — Discovery:** weaken if supposed emergent discoveries are mostly foreseeable omissions that competent specification work captures.
- **BS3 — Human bottleneck:** weaken if spec-centric teams sustain agent parallelism with stable or declining human effort.
- **BS4 — Control illusion:** weaken if runtime evidence adds little predictive or preventive value after controlling for specification quality.
- **BS5 — Layered alternative:** reject where it increases unauthorized drift, security failure, inconsistency, cost, or recovery time.
- **BS6 — High-assurance boundary:** retain strong specification-first methods where they yield superior assurance; weaken that boundary only if adaptive alternatives match assurance with less effort.
- **BS7 — Mining substitution:** reject or narrow where mining does not reduce human specification/research burden or improve discovery after full costs, or where it worsens privacy, security, authority, requirement omission, preference correction, or severe-tail outcomes.

BS5 retains `LG` for a registered stratum only if it is noninferior on every protected outcome and improves a designated adaptation, traceability, recovery, or cost measure by the frozen minimum effect against both controls. It is rejected on drift, security, inconsistency, severe-tail, cost, or recovery margin breach; distinctiveness is rejected if blinded assessors cannot distinguish it from strong evolving-spec practice. High-assurance conclusions remain domain- and obligation-specific.

## 16. Conclusion

The intellectually defensible claim is not that specifications are obsolete or that agents can infer everything humans value. It is that prior completeness may be the wrong control objective for uncertain adaptive work, while strong evolving/spec-anchored practice remains the comparator to beat. Specifications survive as contracts, invariants, interfaces, tests, hazards, formal models, and authoritative commitments. What should be contested is the concentration of governance in a comprehensive human-authored document whose apparent completeness can exceed the knowledge available when it is written, and the assumption that humans must manually restate evidence that authorized systems could mine, challenge, and package for sparse decisions. Whether layered living governance is better remains an empirical question—and one the proposed architecture must be allowed to lose.
