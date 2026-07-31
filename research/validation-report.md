# Validation Report

**Run date:** 2026-07-31
**Scope:** Current canonical working-research artifacts, new autonomous-mining sources, immutable battle packages, publication markers, Markdown structure, source reachability, source-pinpoint gate, operational-evaluation gate, and diff hygiene

## Candidate validated

This report covers the 2026-07-31 autonomous-mining amendment to both papers and their dependent research controls. It does not convert either paper into a peer-reviewed result or clear scholarly/preprint publication.

The amendment adds:

- a first-class [Autonomous Mining Control Plane](./autonomous-mining-control-plane.md);
- continuous research, taste/preference, user/context, opportunity, requirement, codebase, risk, evaluation, telemetry, incident, contradiction, and process mining;
- provenance, authority/consent, freshness, contradiction, sensitivity, retention, correction/deletion, and abstention controls;
- sparse, criteria-triggered human exception packets rather than routine human research, specification, review, or approval;
- `M0`/`M1` treatment definitions plus AF7/BS7 reject/narrow/retain rules;
- protected privacy, profiling, authority, source-integrity, correction, recovery, and severe-tail outcomes.

## Background review lanes

Four read-only background lanes completed before final validation:

1. Paper I architecture and human-role amendment plan;
2. Paper II anti-strawman and specification-bandwidth amendment plan;
3. primary-source evidence and transfer-limit audit;
4. adversarial artifact-consistency, privacy, security, and governance audit.

Their usable findings were integrated. Agent output was treated as review input, not evidence. The final candidate retained the working-draft and major-revision gates.

## Canonical Markdown checks

The canonical set is `README.md`, both files in `papers/`, and the ten top-level Markdown files in `research/`.

- Canonical Markdown files checked: **13**.
- Missing relative Markdown links: **0**.
- Malformed Markdown table rows detected: **0**.
- Invalid JSON files in the repository: **0**.
- Source IDs in the Agent-First map: **20**.
- Source IDs in the Beyond-the-Specification map: **20**.
- Current protocol range: **AF1–AF7 and BS1–BS7**.
- Stale pre-amendment protocol ranges or pinpoint totals in canonical claims: **0**.

The historical battle directories contain immutable snapshots, quoted repository trees, reviewer outputs, and unauthorized-write captures. Their embedded relative-looking paths are historical evidence rather than the current documentation graph; they were not rewritten to point at the new candidate.

## External-source reachability

A GET-based audit checked **69 unique external URLs** linked from the 13 canonical Markdown files:

- HTTP 200: **53**;
- HTTP 202: **6**;
- HTTP 403: **10**;
- transport errors or HTTP 5xx: **0**.

A 403 means the host responded but automated retrieval was denied; it is not treated as content verification. The five newly added official/primary source pages all returned HTTP 200:

1. Christiano et al., *Deep Reinforcement Learning from Human Preferences*;
2. Geifman and El-Yaniv, *SelectiveNet*;
3. NIST AI RMF 1.0;
4. W3C PROV-O;
5. Armstrong and Mindermann, *Occam's Razor Is Insufficient to Infer the Preferences of Irrational Agents*.

Downloaded source artifacts inspected during the amendment had these SHA-256 digests:

| Artifact | SHA-256 |
|---|---|
| Christiano et al. PDF | `3d870cc3b55e170ff6ea50617f595aaac5107b379273aa6205efa2583f3571f4` |
| Geifman and El-Yaniv PDF | `121c044e3fc396f0b274a1bdbbddd1f73f016814ee76a7aed8a6898fb51388f9` |
| NIST AI RMF 1.0 PDF | `7576edb531d9848825814ee88e28b1795d3a84b435b4b797d3670eafdc4a89f1` |
| W3C PROV-O HTML | `6b96671ab84faf12ce3f041aca12c3f93a6df2ed242348810743179a68e69555` |

## Source-pinpoint and epistemic gate

The [pinpoint register](./source-pinpoint-register.md) records quotation and page/section/clause support for **39 of 40** mapped paper entries, plus all **5** doctrine-corpus records.

- AF-S11 remains `BLOCKED` because the substantive Simplex source body was not recovered.
- AF-S11 is excluded from both papers' evidence bridges.
- AF-S16/BS-S16 through AF-S20/BS-S20 are bounded to sparse preference learning in simulated tasks, selective prediction, voluntary lifecycle-risk guidance, provenance representation, and a behavioral-preference identifiability limit.
- No mapped source demonstrates the twelve-miner control plane, calibrated SDLC abstention thresholds, lawful product-taste inference, persistent autonomous software organizations, or reduced human dependence.
- These broader claims remain `INFORMED HYPOTHESIS` or `FRONTIER PROPOSITION` and can fail AF7/BS7.

## Operational-evaluation gate

The [protocol](./preregistration-evaluation-protocol.md) now includes:

- `M0` ordinary search/documentation/human elicitation versus `M1` a registered mining fabric;
- equal-source, equal-tool, equal-compute, and equal-assurance comparisons;
- machine-readable mining-fidelity fields;
- mining discovery, provenance, contradiction, staleness, privacy, correction/deletion, calibration, subgroup, and risk–coverage outcomes;
- a fully accounted human-mining burden measure;
- protected privacy, profiling, source/prompt manipulation, authority, severe-tail, and recovery gates;
- explicit retain/narrow/reject decisions for AF7 and BS7.

Task-specific populations, exposure, numerical margins, sample sizes, instruments, and analysis code remain unfrozen. The protocol is an operational template, not a completed preregistration.

## Battle-package integrity

- Full-context five-CLI `artifact-manifest.sha256`: **PASS**.
- Full-context `audit/extract-and-audit.py`: **PASS**, returned `[]`.
- Earlier hostile-review `artifact-manifest.sha256`: **PASS**.
- The audit script's generated tracked output was restored after the check; archived evidence bytes remain unchanged.

The battle artifacts remain historical adversarial review, not peer review. Their `STOP / MAJOR REVISION` scholarly-release decision remains in force.

## Diff and secret hygiene

- `git diff --check`: **PASS**.
- Diff scan for GitHub tokens, API-key assignments, private-key blocks, AWS access-key IDs, and the local absolute home path: **0 matches**.
- No tracked historical battle artifact is part of the intended amendment diff.
- The original dirty local `main` worktree was not reset, cleaned, stashed, or overwritten; this candidate was prepared in an isolated worktree from the then-current `origin/main`.

## Verdict

**Public working-research repository: `PROCEED` after GitHub review checks pass.**

**Scholarly or preprint release: `STOP / MAJOR REVISION`.** The amendments repair the missing autonomous-mining architecture and reduce routine human dependence at the proposal level. They do not demonstrate that the architecture works, that taste can be inferred legitimately, or that sparse-human operation is superior. Confirmatory empirical claims require a frozen task-specific registration and successful AF7/BS7 tests.
