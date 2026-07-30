# Validation Report

**Run date:** 2026-07-30  
**Scope:** Local structure, publication markers, Markdown tables, source reachability, source-pinpoint gate, and operational-preregistration gate

## Automated checks after remediation

- Markdown files checked: **12**.
- Missing relative Markdown links: **0**.
- Malformed Markdown table rows detected: **0**.
- `git diff --check`: **pass** after whitespace repair.
- Both paper files retain the full `WORKING DRAFT — NOT PEER REVIEWED — CONCEPTUAL AND EVIDENCE REVIEW IN PROGRESS` marker.
- Claim maps contain exactly **1** explicit `BLOCKED` source row: AF-S11.

## External link/status validation

A GET-based check examined **64 unique linked URLs** across the 12 non-battle Markdown files on 2026-07-30 after the five-CLI remediation:

| Result | Count | Interpretation |
|---|---:|---|
| HTTP 200 | 48 | Directly reachable |
| HTTP 202 | 6 | Resolver/request accepted |
| HTTP 403 | 10 | Access-controlled DOI/CORE endpoints denied automated retrieval; identifiers and primary artifacts were checked separately |
| Other failure | 0 | No 4xx/5xx result other than the access-control 403 set |

A malformed Markdown DOI containing parentheses was repaired with percent encoding before the final run.

## Source-pinpoint gate

[`source-pinpoint-register.md`](./source-pinpoint-register.md) records exact quotation plus page/table/section/clause support for **29 of 30** mapped paper entries, including population/task/transfer boundaries and the bounded contrary Becker et al. RCT. It also records all **5** entries in the [complete-specification doctrine corpus](./complete-spec-doctrine-corpus.md). Source PDFs and immutable repository artifacts were downloaded and text-checked during the audit.

Remaining source blockers:

1. **AF-S11 — Seto et al./Simplex:** publisher metadata was verified, but the substantive paper was not accessible. CORE identified a former author-hosted PostScript copy, but the URL is dead and no recoverable public body was found. No exact quote was asserted; the record remains blocked and has been excluded from both papers' evidence bridges.
2. **Dynamic-source exclusion:** the exact METR live-page current-suite threshold remains dynamic. It is excluded from release-stable evidence rather than treated as immutable or confused with a study-specific Threshold Registry.

Cleared source blockers:

1. **BS-S12 — Lehman:** a public university-hosted IEEE scan was inspected. Table I, printed p. 1068/PDF p. 9 supports bounded continuing-change and increasing-complexity wording; printed p. 1069/PDF p. 10 says the laws are not immutable like physical laws.
2. **BS-S7 / AF-S4 — METR:** arXiv v4 supplies immutable automatic-scoring, task-distribution, and longer-horizon limitations. Official METR commit `52d6b564…` immutably records the Time Horizon 1.1 release. The maps no longer depend on the live page for their release-stable wording.
3. **Paper II corpus availability:** five source-pinned primary/first-party artifacts establish narrower specification-as-source, prior-approval/spec-anchored, taxonomic, and bounded model-as-source positions. Piskala is taxonomy rather than endorsement. The purposive corpus does not establish a representative scholarly school, and its iteration and feedback provisions prevent attribution of frozen prior completeness to these five artifacts.

**Gate decision:** `QUALIFY` for internal drafting. AF-S11 and the dynamic METR threshold are not material citation dependencies. Opponent representativeness and treatment distinctiveness remain unresolved. Scholarly/preprint release remains `STOP / MAJOR REVISION` pending the remaining gates below.

## Operational falsification/preregistration gate

[`preregistration-evaluation-protocol.md`](./preregistration-evaluation-protocol.md) now defines:

- AF arms `H`, `C`, `S`, `A` and BS arms `CS`, `IS`, `LG`;
- professional and complete system populations;
- T1–T4 task/consequence/reversibility strata;
- treatment fidelity, verified completeness, assurance-independence, and meaningful-control constructs;
- metric formulas for intervention, defects, drift, containment, common-mode escape, cost, and rare-event bounds;
- protected-outcome noninferiority gates;
- randomization, clustering, budget matching, blinding, multiplicity, missing-data, system-change, and stopping rules;
- minimum-effect/noninferiority/unacceptable-loss/severe-event fields in a Threshold Registry;
- T1–T4 observation periods and hazard-based T4 exposure;
- sentinel-event suspension and condition rejection despite favorable averages;
- explicit retain/narrow/reject decisions for AF1–AF6 and BS1–BS6.

The protocol intentionally does not invent universal numerical margins. A confirmatory study still requires a timestamped task-specific Threshold Registry, frozen systems/tasks/instruments, power/exposure simulation, and analysis code before data collection.

**Gate decision:** `NOT YET PREREGISTERED` for any empirical study. The artifact passes only as an operational template; that is not methodological validation or publication clearance.

## Publication posture and repository state

The published [full-context five-CLI audit](./battles/2026-07-30-full-context-redo/final-synthesis.md) is integrated into this exact candidate tree. Both papers remain public/internal working drafts and the battle is adversarial review, not peer review. No publication, preprint, peer-review, push, license selection, or demonstrated-superiority claim was made. Confirmatory numerical thresholds remain unfrozen until investigators select an empirical design and freeze its task-specific Threshold Registry before data collection.

**Scholarly/preprint decision:** `STOP / MAJOR REVISION`. Remaining gates include a systematic literature search, a representative and correctly attributed opponent basis or still narrower Paper II claims, demonstrated treatment distinguishability, populated/frozen study thresholds and validated instruments, direct comparative evidence, independent scholarly/method review, governance completion, and exact-revision revalidation. A license and citation metadata remain forthcoming and were not invented.
