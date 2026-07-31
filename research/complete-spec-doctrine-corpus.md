# Complete-Specification Doctrine Corpus

**Status:** `WORKING DRAFT — NOT PEER REVIEWED`
**Audit date:** 2026-07-31
**Purpose:** Identify real, steelmanned specification-first, specification-as-source, model-as-source, boundary, and taxonomic positions before attributing a target to a school of practice. This is a purposive corpus, not a systematic review, a representative sample, or evidence that any method improves outcomes.

## Admission rule

A source enters the core corpus only if it is a directly inspected primary or first-party artifact and explicitly makes at least one of these claims:

1. a specification is the primary or authoritative source of truth;
2. implementation must wait for approval of a specification represented as complete for the task;
3. code is generated, regenerated, or treated as subordinate to the specification; or
4. a sufficiently detailed model is transformed into or directly executed as the implementation.

Ordinary requirements engineering, iterative design, contracts, tests, interface descriptions, and formal verification are not enough. “Source of truth” is not silently converted into “frozen before learning.”

## Core corpus

| ID | Source and immutable record | Directly supported doctrine | Anti-strawman boundary | Disposition |
|---|---|---|---|---|
| DC-S1 | GitHub, *Specification-Driven Development*, Spec Kit release `v0.14.4`, commit [`09b99f351a6bb86f23a582c06864e350cd1533b2`](https://github.com/github/spec-kit/blob/09b99f351a6bb86f23a582c06864e350cd1533b2/spec-driven.md), 2026-07-29 | Lines 7–15 say “code serves specifications,” the PRD is “the source that generates implementation,” the specification is the “primary artifact,” and code is continuously regenerated output. Lines 49–51 require executable specifications to be “precise, complete, and unambiguous enough to generate working systems.” | Lines 21–31 begin with an incomplete idea, use iterative dialogue and research, start exploratory generation once artifacts are stable enough but “do not have to be ‘complete,’” and feed production evidence back into the specification. | `INCLUDE — CORE PROPONENT`; strong specification-as-source, not frozen prior completeness. |
| DC-S2 | Tessl, *Spec-Driven Development Tile* `2.0.1`, commit [`b8fdff700a5df98386d82d29f1ef3dc783092daf`](https://github.com/tesslio/spec-driven-development-tile/tree/b8fdff700a5df98386d82d29f1ef3dc783092daf), 2026-03-30: [README](https://github.com/tesslio/spec-driven-development-tile/blob/b8fdff700a5df98386d82d29f1ef3dc783092daf/README.md#L12-L23), [mandatory rule](https://github.com/tesslio/spec-driven-development-tile/blob/b8fdff700a5df98386d82d29f1ef3dc783092daf/rules/spec-before-code.md#L5-L34) | README lines 18–21 require specifications before implementation, stakeholder confirmation, and implementation against approved specifications. Lines 184–194 require confirmation that requirements are complete before approval. The rule says, “Never begin implementation without an approved spec” and requires explicit stakeholder approval. | README lines 198–201 require discovered requirements to update specifications after implementation. The rule exempts trivial changes and allows emergency hotfixes with retroactive specification. | `INCLUDE — CORE PROPONENT`; strong prior approval gate, not lifecycle-wide frozen completeness. |
| DC-S3 | Konrad Piechna, Allegro Tech, “Spec-Driven Development (SDD) — best practices (so far),” official blog-source commit [`34ca682199377cdf9559ba11e57b859ae22f3800`](https://github.com/allegro/blog/blob/34ca682199377cdf9559ba11e57b859ae22f3800/_posts/2026-06-08-spec-driven-development-best-practices.md), published 2026-06-08 | Lines 44–56 define SDD as a specification that is the “single source of truth,” with generated code, and identify spec-as-source as the endpoint where only the specification is human-edited. Lines 183–188 call the specification a complete picture of the desired system and say it describes the entire product. | Lines 47–48 reject one-shot completeness. Lines 65–66 say the article practices spec-anchored co-evolution and is “not quite there yet” on spec-as-source. Lines 122–131 reject a perfect specification and require implementation feedback; lines 208–212 prefer per-feature artifacts over a monolith. | `INCLUDE — STEELMAN/BOUNDARY`; strong living authority claim, explicit rejection of the frozen caricature. |
| DC-S4 | Deepak Babu Piskala, “Spec-Driven Development: From Code to Contract in the Age of AI Coding Assistants,” [arXiv:2602.00180v1](https://arxiv.org/abs/2602.00180v1), 2026-01-30 | PDF p. 1 describes specifications as the source of truth and code as a generated or verified secondary artifact. PDF p. 2, §II.C defines spec-as-source: the specification is the only artifact humans edit, code is entirely generated and never manually modified, and behavioral change means revising the specification and regenerating. | PDF p. 2 calls this “the most radical form of SDD” and distinguishes weaker spec-first and spec-anchored forms. This is an unreviewed technical-report/preprint taxonomy, not outcome evidence, proof of adoption, or endorsement. | `INCLUDE — TAXONOMY / NOT COUNTED AS PROPONENT`; strongest explicit radical endpoint, with publication-status qualification. |
| DC-S5 | Object Management Group, *Model Driven Architecture (MDA), MDA Guide rev. 2.0*, official document [`ormsc/2014-06-01`](https://www.omg.org/cgi-bin/doc?ormsc/14-06-01.pdf), June 2014 | Printed/PDF p. 1 says MDA models can produce system specifications, source code, and executable systems. Printed/PDF p. 10 says automation requires models detailed and precise enough that all business requirements for the information systems are expressed in them. | Printed/PDF p. 10 says not all models are intended or suitable for automated execution. Printed/PDF p. 14 says MDA is not all-or-nothing and may retain manual component development. | `INCLUDE — HISTORICAL BOUNDED PRECEDENT`; model-as-source lineage, not universal whole-product automation. |

## Corpus synthesis

The primary sources support three actual positions:

1. **Specification-as-source:** DC-S1 advocates the specification as authoritative and code as generated output; DC-S4 describes and taxonomizes the radical endpoint without establishing endorsement.
2. **Strong prior-gate/spec-anchored practice:** an approved specification precedes nontrivial implementation and remains governing, while discoveries can revise it (DC-S2, DC-S3).
3. **Bounded model-as-source refinement:** sufficiently precise models can be transformed into or executed as implementations in selected settings (DC-S5).

None of these five artifacts supports attributing a doctrine that a complete, frozen, human-authored specification must precede every investigative execution. The strongest modern advocacy/practice sources explicitly preserve iteration, exploratory generation, implementation feedback, or operational feedback. Because selection was purposive, the corpus cannot establish what the wider field endorses.

## Attribution decision

The paper may continue to analyze the **strong complete-spec doctrine** as a clearly labeled limiting case. When describing actual proponents, it should use the narrower source-backed target:

> **Specification-as-primary-controller doctrine:** the specification should remain the authoritative artifact from which implementation is generated, regenerated, approved, or judged, even though the specification may evolve through controlled feedback.

Any critique that depends specifically on frozen prior completeness must remain an analytic argument or empirical hypothesis, not an attributed description of the modern SDD corpus.

## Relationship to the autonomous-mining amendment

The [Autonomous Mining Control Plane](./autonomous-mining-control-plane.md) does not change the corpus or strengthen attribution of the complete-spec limiting case. It changes the proposed alternative: agents may gather authorized, provenance-bearing evidence before requesting human specification work. This remains distinct from a claim that specification-as-source practices prohibit research or feedback; DC-S1–DC-S3 explicitly include exploration, iteration, or implementation/production feedback.

Accordingly, Paper II must compare `LG-M1` not only with the analytic `CS` condition but with the strongest iterative/spec-anchored `IS` practice. If mining outputs are simply incorporated into an evolving authoritative specification at equal or lower cost and risk, the claimed operating-model distinction weakens or fails.

## Exclusion rule

Do not place a source in the opponent corpus merely because it advocates requirements, tests, contracts, formal models, or a structured requirements/design/tasks workflow. Sources that describe a radical endpoint while rejecting it may inform taxonomy or counterargument, but they are not proponents. Quantitative efficacy claims in practitioner artifacts or the unreviewed preprint are outside this corpus unless independently audited against their underlying primary studies.
