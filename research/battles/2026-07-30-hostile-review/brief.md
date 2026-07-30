# Read-only hostile academic review battle brief

Date anchor: 2026-07-30 UTC.
Repository: [REDACTED_HOME]/Desktop/agent-nextgen-sdlc

Act as a hostile but fair academic reviewer. Inspect every repository file directly, especially both papers, README, both claim-source maps, evidence ledger, preliminary audit, adversarial notes, validation report, and failed OpenAlex artifact. Do not edit, create, delete, stage, or commit anything in the repository. Use live web search and fetch original/primary sources. If live search is unavailable, say so and do not substitute remembered citations.

Evaluate both paper-level theses and the repository-wide thesis. Required coverage:
1. Unsupported inferential leaps and claims whose epistemic labels are still too strong.
2. Conceptual ambiguities and constructs lacking operational definitions.
3. Missing contrary or adjacent literature; distinguish verified primary sources from candidates.
4. Benchmark misuse risks: construct validity, contamination, selection, scaffold/tool-budget differences, pass@k, hidden human labor, temporal instability, and transfer to production.
5. Governance/accountability: authority, responsibility, liability, affected publics, labor, deskilling, environmental cost, moral crumple zones, meaningful control, contestability, auditability, privacy, and security.
6. Conditions that would falsify or materially narrow EACH central thesis and major sub-thesis. Convert vague weakeners into proposed measurable tests where possible.
7. Actionable review notes ordered by release severity, citing file and exact line ranges.
8. Repaired wording for each central thesis, abstract-level conclusion, and any especially problematic passage.
9. A steelman of the strongest opposing position; do not use a waterfall caricature.
10. Detect internal inconsistencies between README, papers, source maps, ledger, and validation claims.

Evidence requirements:
- At least 12 verifiable sources, prioritizing original papers, official standards/law, benchmark papers/cards, and primary artifacts.
- For every source: title, author/organization, date, DOI or stable URL, source type, exact claim supported, and transfer caveat.
- At least 3 serious disconfirming sources or counterarguments.
- Flag inaccessible/licensed sources rather than pretending to inspect them.
- Treat search snippets as discovery only.

Output format:
A. Verdict (accept / minor / major / reject for preprint release)
B. Top release-blocking findings table: severity, file:lines, defect, why it matters, required repair
C. Thesis-by-thesis review, including falsifier table
D. Missing/contrary literature ledger
E. Benchmark and methods audit
F. Governance/accountability audit
G. Repaired wording blocks ready to paste
H. Internal contradictions and unsupported validation claims
I. Residual uncertainties and research plan

Be specific, adversarial, and concise enough to audit. Do not praise process unless it changes the verdict.