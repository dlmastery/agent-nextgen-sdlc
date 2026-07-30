# Claim-to-Source Map: Beyond the Specification

**Version and access date:** 2026-07-30  
**Status:** `WORKING DRAFT — NOT PEER REVIEWED`. This is a purposive evidence map, not a systematic review. Exact quotation/page/table/clause records are in the [pinpoint register](./source-pinpoint-register.md). All fifteen entries have verified pinpoints. The separate [doctrine corpus](./complete-spec-doctrine-corpus.md) maps five directly inspected doctrinal artifacts and their source-specific roles and anti-strawman boundaries. This is not release clearance.

**Evaluation control:** The [operational protocol](./preregistration-evaluation-protocol.md) defines BS1–BS6 populations, comparators, metrics, threshold fields, observation periods, severe-tail rules, and decisions. Numerical fields must be frozen per task stratum before data collection.

## Target definition

This map does **not** attack requirements engineering, contracts, tests, formal specification, safety constraints, interface descriptions, or iterative specification. It tests an analytic limiting case: that humans can and should produce a sufficiently complete governing representation before execution and keep it as the primary controller of adaptive delivery. The [doctrine corpus](./complete-spec-doctrine-corpus.md) verifies a narrower real position—specification as the authoritative source from which implementation is generated, approved, or judged—but does not show a representative modern school demanding a frozen complete specification before every investigative execution.

## Source-backed opponent boundary

GitHub Spec Kit advocates specification-as-source; Tessl supplies a strong prior-approval practice; Allegro is a living spec-anchored steelman and boundary source; Piskala supplies a taxonomy rather than evidence of endorsement; and OMG MDA is a bounded historical standards precedent. These purposively selected first-party or primary records are not a representative school and are not evidence that any practice improves outcomes. Their source-specific iteration and feedback provisions block attribution of **frozen prior completeness** to these five artifacts.

## Steelman: what specifications do well

| ID | Status | Epistemic label and bounded claim | Primary source | Scope / limit |
|---|---|---|---|---|
| BS-S1 | `PASS` | `EVIDENCE` Requirements engineering supports analysis, validation, design, and verification while remaining interleaved, iterative, human-centered, and evolutionary. | Nuseibeh and Easterbrook, [DOI](https://doi.org/10.1145/336512.336523), [primary PDF](https://www.cs.toronto.edu/~sme/papers/2000/ICSE2000.pdf) | Roadmap/synthesis, not a controlled process comparison. |
| BS-S2 | `PASS` | `EVIDENCE` Explicit artifacts can support review, testing, knowledge retention, and coordination even though real projects cannot be derived perfectly from complete requirements. | Parnas and Clements, [DOI](https://doi.org/10.1109/TSE.1986.6312940), [primary PDF](https://users.ece.utexas.edu/~perry/education/SE-Intro/fakeit.pdf) | Analytical and experience-based, not randomized evidence. |
| BS-S3 | `PASS` | `EVIDENCE` Preconditions, postconditions, and invariants make module obligations explicit. | Meyer, “Applying Design by Contract,” [DOI](https://doi.org/10.1109/2.161279) | Module obligations do not capture all stakeholder intent or environmental behavior. |
| BS-S4 | `PASS` | `EVIDENCE` The seL4 work established machine-checked refinement from an abstract specification to an 8,700-line C microkernel under stated assumptions and exclusions. | Klein et al., [DOI](https://doi.org/10.1145/1629575.1629596), [primary paper](https://trustworthy.systems/publications/nicta_full_text/1852.pdf) | Exceptional high-assurance system; conformance to a model is not proof that the model contains every desired real-world property. |
| BS-S5 | `QUALIFY` | `EVIDENCE` AWS engineers reported TLA+ model checking exposed subtle design errors and supported safer optimization across ten internally described systems. | Newcombe et al., [DOI](https://doi.org/10.1145/2699417), [author manuscript](https://lamport.azurewebsites.net/tla/formal-methods-amazon.pdf) | First-party industrial report; models critical algorithms, not complete products. |
| BS-S6 | `QUALIFY` | `EVIDENCE` FAA AC 20-115D recognizes DO-178C and supplements, including DO-333, as acceptable but not exclusive means of compliance. | [FAA AC 20-115D](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-115D.pdf) | Do not call DO-178C a universally binding regulation; detailed obligations require licensed text and applicability analysis. |
| BS-S7 | `QUALIFY` | `EVIDENCE` METR's versioned study says all evaluated tasks are automatically scorable; this reduces open-endedness and the need for value judgments, while realistic work often lacks automatic scoring and adds agents, constraints, dynamic environments, and high-reliability requirements. | Kwa et al., [arXiv v4](https://arxiv.org/abs/2503.14499v4), PDF pp. 9 and 19 | Immutable support replaces the live-page wording. It does not establish that the suite represents economically valuable labor or that automated scoring is independent assurance. |

## Evidence against a strong complete-spec doctrine

| ID | Status | Epistemic label and bounded claim | Primary source | Scope / limit |
|---|---|---|---|---|
| BS-S8 | `PASS` | `EVIDENCE` Commissioners may be unable to state everything they know or want; implementation reveals relevant facts; external changes invalidate decisions; and designers backtrack. | Parnas and Clements, [DOI](https://doi.org/10.1109/TSE.1986.6312940) | The authors still defend disciplined reconstruction and documentation. |
| BS-S9 | `PASS` | `EVIDENCE` Stakeholder goals can be tacit, distributed, conflicting, and changed by the system itself, making requirements work lifecycle-wide rather than one-time capture. | Nuseibeh and Easterbrook, [DOI](https://doi.org/10.1145/336512.336523) | Conceptual synthesis; not a quantified process comparison. |
| BS-S10 | `PASS` | `EVIDENCE` In a survey of 228 companies in ten countries, respondents frequently reported incomplete/hidden requirements, communication flaws, moving targets, and underspecification among important RE problems. | Méndez Fernández et al., [DOI](https://doi.org/10.1007/s10664-016-9451-7), [preprint](https://arxiv.org/abs/1611.10288) | Reported practitioner experience, heterogeneous sample, no causal proof that an adaptive method solves these problems. |
| BS-S11 | `PASS` | `EVIDENCE` Royce’s 1970 paper called the straightforward sequential implementation risky and advocated feedback and an early pilot; it was not an endorsement of naïve one-pass waterfall. | Royce, [primary PDF](https://www.cs.umd.edu/class/spring2003/cmsc838p/Process/waterfall.pdf) | Historical correction, not agent-era evidence. |
| BS-S12 | `PASS` | `EVIDENCE` Lehman formulated continuing-change and increasing-complexity laws for established evolving-program environments, while explicitly describing the laws as statistical abstractions rather than immutable physical laws. | Lehman, [DOI](https://doi.org/10.1109/PROC.1980.11805), [public university-hosted IEEE scan](https://users.ece.utexas.edu/~perry/education/SE-Intro/lehman.pdf) | Historical framework with system/project/organization boundaries; not a universal prescription or agent-era comparison. |
| BS-S13 | `QUALIFY` | `EVIDENCE` SWE-agent’s results and ablations show that bounded repository agents act through iterative environment feedback and that interface design can affect success. | Yang et al., [arXiv v3](https://arxiv.org/abs/2405.15793v3) | Does not compare living versus complete specifications or establish enterprise autonomy. |
| BS-S14 | `QUALIFY` | `EVIDENCE` Reflexion used feedback and stored reflection to improve later attempts on bounded tasks. | Shinn et al., [NeurIPS paper](https://proceedings.neurips.cc/paper_files/paper/2023/file/1b44b878bb782e6954cd888628510e90-Paper-Conference.pdf) | Bounded benchmarks, feedback-dependent, no formal guarantee or persistent organization. |
| BS-S15 | `QUALIFY` | `EVIDENCE` AgentCoder separated programmer, test-designer, and test-executor roles and iterated with generated tests on code-snippet benchmarks. | Huang et al., [arXiv v3](https://arxiv.org/abs/2312.13010v3) | Unreviewed preprint; HumanEval/MBPP; generated tests are not independent assurance; no long-running repository, deployment, or changing stakeholders. |

## Argument bridge

1. `EVIDENCE`: Requirements knowledge can be incomplete, tacit, conflicting, and evolutionary (BS-S8–S12). Lehman's laws are bounded to established evolving-program environments and are not immutable universals.
2. `EVIDENCE`: Explicit contracts and formal models can expose errors and establish selected properties under assumptions (BS-S1–S7).
3. `EVIDENCE`: Bounded systems show distinct mechanisms: SWE-agent revises actions within an environment; Reflexion stores textual reflections across attempts; AgentCoder, an unreviewed preprint, iterates against generated tests on code snippets. None establishes durable organizational learning or independent assurance (BS-S13–S15).
4. `INFORMED HYPOTHESIS`: When agent investigation and execution outrun human maintenance of a comprehensive document, a frozen human-authored specification may become stale or costly as the primary controller.
5. `FRONTIER PROPOSITION`: A better default may be minimally sufficient living intent, executable boundaries, a reconciled technical blueprint, constrained execution, runtime evidence, and independent gates.

Steps 4 and 5 are not directly demonstrated by steps 1–3.

## Retention rule

Increase up-front rigor with consequence, irreversibility, stable formalizable hazards, organizational boundaries, procurement, proof obligations, weak runtime observability, and inability to roll back. Permit more bounded adaptation when actions are sandboxed, least-privileged, observable, reversible, independently evaluated, traceable, and escalated on uncertainty or normative conflict.

## Failed claims

| Claim | Disposition | Reason |
|---|---|---|
| Adaptive agent teams have empirically made complete human-authored specifications obsolete. | `FAIL` | No verified persistent-team comparative study found. |
| Runtime feedback can replace contracts or independent oracles. | `FAIL` | The cited adaptive systems depend on feedback criteria and tests. |
| Formal conformance proves that a system solves the right real-world problem. | `FAIL` | Verification is conditional on the validity and scope of the specification and assumptions. |
| More prose necessarily produces shared understanding or control. | `FAIL` | Document volume and semantic agreement are different variables; no direct monotonic evidence. |
| The living-intent architecture is established consensus. | `FAIL` | It is an evidence-informed synthesis and `FRONTIER PROPOSITION`. |

## Paper-level falsifiers

The critique is materially weakened if matched studies show that complete human-authored up-front specifications consistently reduce total cost, defects, incidents, unauthorized drift, and expert attention relative to living layered alternatives; remain accurate without costly revision; and scale with agent parallelism. Evidence from one domain must not be generalized automatically to safety-critical or regulated domains.
