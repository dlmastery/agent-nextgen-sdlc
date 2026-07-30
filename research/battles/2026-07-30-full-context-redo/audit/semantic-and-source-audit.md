# Semantic and primary-source audit

## Acceptance audit

All five accepted dossiers passed the run-level acceptance gate:

- expected full-context SHA-256 present;
- sections A–J present;
- substantive dossier rather than a plan or placeholder;
- at least 15 source-ledger entries per dossier;
- current snapshot references spanning papers and research controls;
- live-search evidence in structured events where the CLI exposed it;
- zero reviewer-attributable worktree changes.

Text-only Grok and Antigravity output did not expose structured search events. Their readiness probes showed native live search, and their accepted dossiers contained current inspected sources; this is weaker provenance than Claude, Codex, and OpenCode's retained tool events and is recorded rather than hidden.

## Independently retained findings

### PASS — strong enough to drive revision

1. **Categorical README forecast.** The README's “will be agent-first” wording is materially stronger than Paper I's conditional frontier proposition and should be narrowed.
2. **Missing L5/partial-L6 operationalization.** The README requires autonomy, authority, supervision, persistence, and escalation properties, but the papers do not operationalize the motivating L5/partial-L6 symbiotic-teaming construct.
3. **No comparative support for superiority.** Current coding-agent and human–AI evidence does not establish that agent-first, sparse-steering, nested-agent assurance, or layered governance outperforms bounded alternatives in production.
4. **Protocol is not a completed preregistration.** The Threshold Registry remains unfrozen and unpopulated; the artifact is an operational template.
5. **Opponent-corpus weakness.** Paper II's corpus is useful for defining a practitioner/vendor position, but it does not establish a representative peer-reviewed scholarly school advocating whole-system prior completeness.
6. **Treatment distinguishability.** Living intent, living blueprint, executable constraints, and reconciliation may be observationally indistinguishable from well-engineered evolving/spec-anchored development unless blinded assessors and fidelity rules can separate them.
7. **Missing contrary METR trial.** Becker et al., arXiv:2507.09089, randomized 246 tasks among 16 experienced developers and reported a 19% completion-time increase with early-2025 AI tools, while participants expected a speedup. This bounded result is directly relevant contrary evidence but does not transfer to 2026 autonomous systems or greenfield work.
8. **Dynamic METR citation mismatch.** The “measurements above 16 hours are unreliable” statement belongs to a changing METR dashboard, not the dated Time Horizon 1.1 article used as the paper citation. The repository's own register already treats that sentence as dynamic and not release-stable.
9. **Assurance-independence gap.** Nested agent review needs explicit separation rules covering provider/model lineage, prompts, retrieval, tools, credentials, evidence channels, incentives, and compromise domains. Provenance and observability do not prove semantic correctness.
10. **Hidden human labor.** Task construction, environment repair, oracle creation, security adjudication, specification maintenance, exception handling, monitoring, tool engineering, and benchmark curation need explicit denominators.
11. **Governance omissions.** Affected-public standing, contestability, remedy, incident investigation, labor and deskilling, privacy, environmental cost, allocation of liability, and limits of meaningful control are not integrated into the decision rules.
12. **Systematic-review gap.** The literature collection is purposive. It has no reproducible database/query record, screening flow, duplicate handling, exclusions, or quality appraisal sufficient for completeness claims.

### QUALIFY — useful criticism with narrower wording

- **SWE-Bench+ contamination.** The inspected preprint reports solution leakage and weak tests and, for an analyzed SWE-agent/GPT-4 setting, a reduction from 12.47% toward approximately 3.97% after filtering. This is a benchmark-specific warning, not a correction transferable to every SWE-bench variant or current model.
- **Paper II corpus.** Absence of a peer-reviewed proponent blocks claims about a scholarly school; it does not make practitioner or standards-oriented critique illegitimate. The paper should name the narrower target precisely.
- **Piskala classification.** A taxonomy that describes spec-as-source and when simpler approaches suffice is not automatically a proponent. It may still be used to define the position if attribution distinguishes description from endorsement.
- **Protocol's 50% treatment-fidelity rules.** These are operational design choices, not claimed safety or superiority margins. They require justification and sensitivity analysis, but calling them fabricated empirical safety thresholds would be inaccurate.
- **Moral-crumple-zone transfer.** Elish and automation literature motivate a serious accountability hypothesis. They do not directly prove that the proposed SDLC creates such failures.
- **Environmental-cost claim.** NIST AI RMF 1.0 explicitly includes environmental impact and sustainability assessment. It is voluntary guidance, not evidence that any particular agent architecture has a quantified environmental burden.

### FAIL / reject from synthesis

1. **“Agent-first is legally nonviable under current EU law.”** This is too categorical. Directive (EU) 2024/2853 includes software and AI systems as products for no-fault product liability and applies to products placed on the market or put into service after 9 December 2026, subject to scope and national transposition. It does not by itself outlaw an agent-first operating model.
2. **Generalizing EU AI Act Article 14 to every coding agent.** Article 14 governs high-risk AI systems within that Regulation's scope and requires proportionate human oversight, awareness of automation bias, and override/interruption capability. Applicability requires a system- and use-case-specific legal analysis.
3. **Treating an unofficial consolidated-law mirror as primary law.** Official EUR-Lex text must control.
4. **“Direct transfer” from classic automation studies.** Bainbridge, Parasuraman, Endsley, and Elish provide constitutive theory and failure hypotheses; they are not direct empirical tests of frontier software-agent teams.
5. **Provenance as correctness.** Trace integrity and attribution can support audits but cannot validate semantics, expose hidden reasoning, or guarantee honest self-reporting.

## Primary artifacts independently inspected by Hermes

| Artifact | What was verified | Boundary |
|---|---|---|
| Directive (EU) 2024/2853, official EUR-Lex PDF | Software, including AI systems, is treated as a product; no-fault product-liability scope applies to products placed on market/put into service after 9 Dec 2026 | Legal applicability and national implementation remain fact-specific |
| Regulation (EU) 2024/1689, Article 14, official EUR-Lex PDF | High-risk-system oversight includes understanding limitations, automation-bias awareness, interpretation, disregard/override, and safe interruption | Not a universal mandate for all coding agents |
| NIST AI RMF 1.0, official PDF | Environmental, privacy, affected-community, fail-safe, resilience, and accountability concerns are within the framework | Voluntary risk-management guidance, not outcome evidence |
| Becker et al., arXiv:2507.09089 | 16 developers, 246 tasks, randomized AI availability, approximately five years' repository experience, measured 19% slowdown | Early-2025 tools, experienced OSS developers, bounded repositories |
| SWE-Bench+, arXiv:2410.06992 | Preprint reports solution leakage, weak tests, and benchmark-specific filtered performance changes | Preprint and analyzed snapshots only; no production transfer |

## Result

The five dossiers are accepted as battle artifacts. Their shared scholarly/preprint verdict is retained, but individual reviewer assertions are adopted only at the PASS/QUALIFY strength above.
