# Claim-to-Source Map: Beyond the Specification

**Version and access date:** 2026-07-30  
**Status:** Working evidence map; not a systematic review; not peer reviewed. Exact quotation/page/table/clause records are maintained in the [primary-source pinpoint register](./source-pinpoint-register.md). Pinpoints are verified for 14 of 15 entries; BS-S12 remains blocked for inaccessible substantive full text, and BS-S7 retains a dynamic-source qualification. This remains an internal draft, not a release clearance.

**Evaluation control:** The [operational preregistration and evaluation protocol](./preregistration-evaluation-protocol.md) defines populations, comparators, metrics, thresholds, observation periods, severe-tail rules, and claim-level decisions for BS1–BS6. Numerical threshold fields remain to be frozen for each confirmatory task stratum before data collection.

## Target definition

This map does **not** attack requirements engineering, contracts, tests, formal specification, safety constraints, interface descriptions, or iterative specification. It tests an analytic limiting case: that humans can and should produce a sufficiently complete governing representation before execution and keep it as the primary controller of adaptive delivery. No representative corpus has yet been mapped to show that an actual school endorses this doctrine; attribution remains blocked.

## Steelman: what specifications do well

| ID | Status | Epistemic label and bounded claim | Primary source | Scope / limit |
|---|---|---|---|---|
| BS-S1 | `PASS` | `EVIDENCE` Requirements engineering supports analysis, validation, design, and verification while remaining interleaved, iterative, human-centered, and evolutionary. | Nuseibeh and Easterbrook, [DOI](https://doi.org/10.1145/336512.336523), [primary PDF](https://www.cs.toronto.edu/~sme/papers/2000/ICSE2000.pdf) | Roadmap/synthesis, not a controlled process comparison. |
| BS-S2 | `PASS` | `EVIDENCE` Explicit artifacts can support review, testing, knowledge retention, and coordination even though real projects cannot be derived perfectly from complete requirements. | Parnas and Clements, [DOI](https://doi.org/10.1109/TSE.1986.6312940), [primary PDF](https://users.ece.utexas.edu/~perry/education/SE-Intro/fakeit.pdf) | Analytical and experience-based, not randomized evidence. |
| BS-S3 | `PASS` | `EVIDENCE` Preconditions, postconditions, and invariants make module obligations explicit. | Meyer, “Applying Design by Contract,” [DOI](https://doi.org/10.1109/2.161279) | Module obligations do not capture all stakeholder intent or environmental behavior. |
| BS-S4 | `PASS` | `EVIDENCE` The seL4 work established machine-checked refinement from an abstract specification to an 8,700-line C microkernel under stated assumptions and exclusions. | Klein et al., [DOI](https://doi.org/10.1145/1629575.1629596), [primary paper](https://trustworthy.systems/publications/nicta_full_text/1852.pdf) | Exceptional high-assurance system; conformance to a model is not proof that the model contains every desired real-world property. |
| BS-S5 | `QUALIFY` | `EVIDENCE` AWS engineers reported TLA+ model checking exposed subtle design errors and supported safer optimization across ten internally described systems. | Newcombe et al., [DOI](https://doi.org/10.1145/2699417), [author manuscript](https://lamport.azurewebsites.net/tla/formal-methods-amazon.pdf) | First-party industrial report; models critical algorithms, not complete products. |
| BS-S6 | `QUALIFY` | `EVIDENCE` FAA AC 20-115D recognizes DO-178C and supplements, including DO-333, as acceptable but not exclusive means of compliance. | [FAA AC 20-115D](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-115D.pdf) | Do not call DO-178C a universally binding regulation; detailed obligations require licensed text and applicability analysis. |
| BS-S7 | `QUALIFY` | `EVIDENCE` METR describes its current tasks as self-contained and well-specified, with clear success criteria that can be automatically evaluated. | [METR time horizons](https://metr.org/time-horizons/), dynamic page accessed 2026-07-30; pinpoint register BS-S7 | The suite’s cleanliness is a measurement advantage and a transfer limitation. “Evaluation tractability” is an inference; the source does not say “independently scored.” An immutable official snapshot remains required for release-stable citation. |

## Evidence against a strong complete-spec doctrine

| ID | Status | Epistemic label and bounded claim | Primary source | Scope / limit |
|---|---|---|---|---|
| BS-S8 | `PASS` | `EVIDENCE` Commissioners may be unable to state everything they know or want; implementation reveals relevant facts; external changes invalidate decisions; and designers backtrack. | Parnas and Clements, [DOI](https://doi.org/10.1109/TSE.1986.6312940) | The authors still defend disciplined reconstruction and documentation. |
| BS-S9 | `PASS` | `EVIDENCE` Stakeholder goals can be tacit, distributed, conflicting, and changed by the system itself, making requirements work lifecycle-wide rather than one-time capture. | Nuseibeh and Easterbrook, [DOI](https://doi.org/10.1145/336512.336523) | Conceptual synthesis; not a quantified process comparison. |
| BS-S10 | `PASS` | `EVIDENCE` In a survey of 228 companies in ten countries, respondents frequently reported incomplete/hidden requirements, communication flaws, moving targets, and underspecification among important RE problems. | Méndez Fernández et al., [DOI](https://doi.org/10.1007/s10664-016-9451-7), [preprint](https://arxiv.org/abs/1611.10288) | Reported practitioner experience, heterogeneous sample, no causal proof that an adaptive method solves these problems. |
| BS-S11 | `PASS` | `EVIDENCE` Royce’s 1970 paper called the straightforward sequential implementation risky and advocated feedback and an early pilot; it was not an endorsement of naïve one-pass waterfall. | Royce, [primary PDF](https://www.cs.umd.edu/class/spring2003/cmsc838p/Process/waterfall.pdf) | Historical correction, not agent-era evidence. |
| BS-S12 | `BLOCKED` | The conventional continuing-change/increasing-complexity summary is not release-admissible from this map until the original substantive text is inspected. | Lehman, [DOI](https://doi.org/10.1109/PROC.1980.11805); pinpoint register BS-S12 | Publisher metadata was verified, but no exact source quotation/page/table was accessible. Do not treat “laws” as physical laws or universal process prescriptions. |
| BS-S13 | `QUALIFY` | `EVIDENCE` SWE-agent’s results and ablations show that bounded repository agents act through iterative environment feedback and that interface design can affect success. | Yang et al., [arXiv](https://arxiv.org/abs/2405.15793) | Does not compare living versus complete specifications or establish enterprise autonomy. |
| BS-S14 | `QUALIFY` | `EVIDENCE` Reflexion used feedback and stored reflection to improve later attempts on bounded tasks. | Shinn et al., [NeurIPS paper](https://proceedings.neurips.cc/paper_files/paper/2023/file/1b44b878bb782e6954cd888628510e90-Paper-Conference.pdf) | Bounded benchmarks, feedback-dependent, no formal guarantee or persistent organization. |
| BS-S15 | `QUALIFY` | `EVIDENCE` AgentCoder separated programmer, test-designer, and test-executor roles and iterated with generated tests on code-snippet benchmarks. | Huang et al., [arXiv](https://arxiv.org/abs/2312.13010) | Preprint; HumanEval/MBPP; no long-running repository, deployment, or changing stakeholders. |

## Argument bridge

1. `EVIDENCE`: Requirements knowledge can be incomplete, tacit, conflicting, and evolutionary (BS-S8–S11). BS-S12 remains blocked and is not used in this premise.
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
