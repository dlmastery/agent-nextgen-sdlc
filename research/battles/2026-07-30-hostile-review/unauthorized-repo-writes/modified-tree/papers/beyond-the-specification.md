# Beyond the Specification

## An Academic Critique of Specification-Driven Development for Frontier Agent Teams

**Status:** `WORKING DRAFT`  
**Review status:** Not peer reviewed; conceptual and evidence review in progress  
**Draft date:** 2026-07-30  
**Evidence map:** [`../research/claim-source-map-beyond-specification.md`](../research/claim-source-map-beyond-specification.md)  
**Adversarial review:** [`../research/adversarial-review-notes.md`](../research/adversarial-review-notes.md)
**Source pinpoints:** [`../research/source-pinpoint-register.md`](../research/source-pinpoint-register.md)
**Evaluation protocol:** [`../research/preregistration-evaluation-protocol.md`](../research/preregistration-evaluation-protocol.md)

## Abstract

This working paper critiques an analytic limiting case of specification-driven development: the doctrine that a sufficiently complete human-authored specification should precede and principally govern software execution. The draft has not yet established a representative school that endorses this limiting case. It does not reject requirements, contracts, invariants, tests, interface descriptions, policies, formal models, or certification evidence. It asks whether specification completeness remains a sound control objective when persistent agent teams can investigate alternatives, discover constraints, and respond to execution evidence. Requirements-engineering literature already recognizes tacit, conflicting, and evolutionary knowledge, while formal-methods cases show that precise specifications can expose errors and establish selected properties under explicit assumptions. Bounded agent studies show that execution feedback can improve action without demonstrating persistent autonomous organizations. The paper therefore treats its agent-era claims as hypotheses. It proposes layered governance through living intent, executable boundaries, a reconciled technical blueprint, constrained action, runtime evidence, and independent gates. A linked operational protocol compares complete-spec, strong iterative/spec-anchored, and layered living-governance conditions with protected outcomes and severe-tail rules. Task-specific numerical margins still require a timestamped Threshold Registry before confirmatory data collection.

## 1. The target is a doctrine, not every specification

A specification may be prose, a contract, an invariant, a model, a test, an interface description, a safety constraint, or an acceptance condition. Criticizing all of these together would be incoherent.

The target here is narrower, but at this stage it is an **analytic limiting case**, not a doctrine this draft has shown a representative school to endorse:

> **Strong complete-spec doctrine:** humans can and should create a sufficiently complete governing representation before execution, and that representation should remain the primary controller of adaptive delivery. “Sufficiently complete” and “primary controller” still require operational definitions and a source-backed corpus before this limiting case can be attributed to actual methods.

> `INFORMED HYPOTHESIS` In persistent agent-led delivery, requiring humans to encode a sufficiently complete governing specification before execution may become a bottleneck or source of false confidence when decision-relevant knowledge emerges through implementation and operation.

> `FRONTIER PROPOSITION` The successor is not specification-free development but layered, traceable governance across living intent, executable constraints, technical models, constrained action, runtime evidence, and independent gates.

No verified primary source directly compares these operating models in persistent, repository-scale agent teams. The paper’s central agent-era inference is not `EVIDENCE`.

## 2. Research questions

1. Which practices are grouped under specification-driven development, and which one is criticized?
2. What decision-relevant knowledge can be represented before execution, and what emerges through investigation?
3. When does conformance predict acceptable behavior, and when does it create only an appearance of control?
4. Does human specification maintenance become a bottleneck as agent execution and parallelism increase?
5. When is divergence harmful drift and when is it justified learning?
6. Which forms—contracts, invariants, policies, interfaces, tests, safety constraints, or regulated artifacts—remain indispensable?
7. Does layered living governance produce better risk-adjusted outcomes than strong specification-first practice?
8. Where does specification-first remain superior?

## 3. Taxonomy

**Spec-first.** A substantial specification precedes implementation.

**Spec-anchored.** A specification remains a principal coordination artifact but evolves with implementation.

**Specification-as-source.** Downstream artifacts are generated from or treated as subordinate to the specification.

**Formal specification.** A mathematically precise model used to state or reason about selected behavior or properties.

**Executable constraint.** A machine-checkable contract, invariant, test, policy, or acceptance condition.

**Completeness.** Not document length. Candidate dimensions include behavioral, interface, exception, decision, and traceability coverage. The paper cannot test its thesis until completeness has an operational measure.

**Discovery.** Decision-relevant information generated through prototyping, execution, testing, environmental inspection, or operation.

**Drift.** A changed relationship among intent, blueprint, implementation, and evidence. Drift is not inherently illegitimate.

## 4. The strongest case for specification

The strongest defender does not insist on a frozen prose document. The defender argues that explicit artifacts externalize intent, constrain unreliable generation, stabilize interfaces, preserve institutional memory, enable audit and testing, make disagreement visible, and support formal reasoning.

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

Bounded coding agents revise actions through interface and execution feedback ([SWE-agent](https://arxiv.org/abs/2405.15793)). Reflexion stores textual reflections across attempts on bounded tasks ([Shinn et al.](https://proceedings.neurips.cc/paper_files/paper/2023/file/1b44b878bb782e6954cd888628510e90-Paper-Conference.pdf)). AgentCoder is an unreviewed preprint evaluated on HumanEval and MBPP code snippets; it separates generated programmer, test-designer, and test-executor roles, but its generated tests are not independent assurance ([Huang et al.](https://arxiv.org/abs/2312.13010)).

> `EVIDENCE` These systems demonstrate different mechanisms of within-evaluation action revision or across-attempt textual memory on bounded tasks. They do not establish durable learning, organization-level knowledge revision, or independent assurance.

> `INFORMED HYPOTHESIS` If persistent agent teams investigate and execute technical alternatives faster than humans can maintain a comprehensive governing document, forcing humans to pre-decide every technical question may reduce throughput without increasing legitimate control.

This claim must include specification, review, correction, and incident costs. It fails if spec-centric teams scale with stable human effort and superior risk-adjusted outcomes.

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
2. **Executable boundaries** where precision is possible: contracts, invariants, tests, policies, interfaces, and hazards.
3. **Living technical blueprint** recording architecture, assumptions, decisions, and uncertainty.
4. **Constrained action** through least privilege, sandboxes, staged change, and explicit escalation.
5. **Runtime assurance** from independent evaluation and operation.
6. **Traceable reconciliation** among intent, blueprint, implementation, and evidence.
7. **Uncertainty registers** that preserve unresolved questions instead of laundering them into confident prose.
8. **Versioned authority and evidence histories** for accountability and recovery.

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

**The critique attacks a waterfall caricature.** It does if it targets requirements engineering generally. The current draft therefore treats the strong complete-spec doctrine only as an analytic limiting case and admits that iterative/spec-anchored methods may already embody much of the proposed alternative. Attribution to an actual school remains blocked until a representative source corpus is assembled.

**Agents need more specification, not less.** Often true. Unreliable agents benefit from stable interfaces, tests, safety constraints, and independent oracles. The dispute concerns concentration in a comprehensive human-authored ex ante controller, not the quantity of machine-checkable boundaries.

**Runtime evidence is too late.** Sometimes. Catastrophic, irreversible, or unobservable failures demand stronger prior assurance. The retention rule makes this a boundary condition.

**Living artifacts are specifications under another name.** Substantially true in the broad sense. The claimed distinction is distributed authority, explicit uncertainty, continuous reconciliation, and the absence of prior completeness as the central objective. If these cannot be operationally distinguished from strong evolving-spec practice, the novelty claim fails.

## 14. Limitations

This paper does not establish that specifications generally reduce quality; that SDD is uniform; that runtime evidence replaces contracts or assurance cases; that adaptive agent teams are reliable; that agents can discover contested human values; that regulated artifacts may be omitted; or that the proposed system is cheaper or safer. The literature map is purposive, not systematic. Agent evidence comes from bounded tasks and frequently depends on explicit tests or evaluators.

## 15. Operational evaluation and rejection agenda

The repository's [operational preregistration and evaluation protocol](../research/preregistration-evaluation-protocol.md) now defines `CS` complete-spec, `IS` strong iterative/spec-anchored, and `LG` layered living-governance treatments; verified completeness dimensions; professional and system populations; T1–T4 task strata; discovery adjudication; protected outcomes; metric formulas; randomization; observation periods; severe-tail suspension; and claim-level retain/narrow/reject decisions. It requires a pre-data Threshold Registry for every claim × stratum × metric. Because task-specific numerical margins and samples are not yet frozen, this is an operational protocol but not a completed empirical preregistration.

- **BS1 — Prior completeness:** weaken if increasing verified completeness consistently improves risk-adjusted outcomes without disproportionate delay.
- **BS2 — Discovery:** weaken if supposed emergent discoveries are mostly foreseeable omissions that competent specification work captures.
- **BS3 — Human bottleneck:** weaken if spec-centric teams sustain agent parallelism with stable or declining human effort.
- **BS4 — Control illusion:** weaken if runtime evidence adds little predictive or preventive value after controlling for specification quality.
- **BS5 — Layered alternative:** reject where it increases unauthorized drift, security failure, inconsistency, cost, or recovery time.
- **BS6 — High-assurance boundary:** retain strong specification-first methods where they yield superior assurance; weaken that boundary only if adaptive alternatives match assurance with less effort.

The layered alternative is retained for a registered stratum only if it is noninferior on every protected outcome and improves a designated adaptation, traceability, recovery, or cost measure by the frozen minimum consequential effect against both `CS` and `IS`. It is rejected where unauthorized drift, security failure, inconsistency, severe tails, cost, or recovery breaches a frozen margin. Its novelty claim is rejected if blinded assessors cannot distinguish it operationally from strong evolving-spec practice. High-assurance conclusions remain domain- and obligation-specific.

## 16. Conclusion

The intellectually defensible claim is not that specifications are obsolete. It is that prior completeness may be the wrong control objective for uncertain adaptive work. Specifications survive as contracts, invariants, interfaces, tests, hazards, formal models, and authoritative commitments. What should be contested is the concentration of governance in a comprehensive human-authored document whose apparent completeness can exceed the knowledge available when it is written. Whether layered living governance is better remains an empirical question—and one the proposed architecture must be allowed to lose.
