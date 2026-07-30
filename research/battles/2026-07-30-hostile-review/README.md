# Hostile academic review battle — 2026-07-30

**Run ID:** `agent-nextgen-battle-20260730T002405Z`  
**Reviewed repository snapshot:** `26b01c6`  
**Review mode:** read-only, heterogeneous all-CLI battle with live-source research  
**Final disposition:** reject both papers for preprint release; retain as working drafts pending major revision

> **Superseded for decision-making:** this historical run did not prove delivery of the complete user and current repository context to every CLI. It is retained for provenance only. Use the [full-context redo](../2026-07-30-full-context-redo/README.md) for the corrected review.

## Accepted reviewer artifacts

| Reviewer | Lens | Artifact | Classification |
|---|---|---|---|
| Claude Code | scholarly argumentation, requirements engineering, formal methods, opponent validity | [`claude.md`](./claude.md) | Substantive; strongest source/attribution audit |
| Codex | empirical methods, causal inference, benchmark validity, preregistration | [`codex.md`](./codex.md) | Substantive; strongest study-design audit |
| Grok | security, correlated failure, assurance independence, benchmark gaming | [`grok.md`](./grok.md) | Substantive after two rejected attempts |
| OpenCode | governance, accountability, labor, law, affected publics | [`opencode.md`](./opencode.md) | Substantive; several current-source claims required qualification |
| Antigravity | human factors, joint cognitive systems, operating-model novelty | [`agy-full-report.md`](./agy-full-report.md) ([raw launcher output](./agy.md)) | Substantive; several proposed thresholds were rejected as arbitrary |

## Control and synthesis

- [`brief.md`](./brief.md) — shared hostile-review brief.
- [`manifest.json`](./manifest.json) — initial run metadata.
- [`final-synthesis.md`](./final-synthesis.md) — audited cross-reviewer conclusions.
- [`artifact-manifest.sha256`](./artifact-manifest.sha256) — checksums for the published evidence set.

## Failed and superseded attempts

The `*.attempt*`, `*.err`, and `codex.log` files are retained intentionally. Exit code zero was not treated as success: placeholder-only output, denied file access, missing binaries, unavailable model identifiers, and sandbox failures were classified and relaunched.

## Unauthorized repository-write evidence

The battle was explicitly read-only. A reviewer-side process nevertheless wrote files and modified tracked content. Those changes were not accepted. They were preserved under [`unauthorized-repo-writes/`](./unauthorized-repo-writes/) and then removed from the reviewed checkout. The repository was restored to the reviewed snapshot before synthesis.

## Interpretation warning

These are adversarial reviewer dossiers, not authoritative findings. The final synthesis rejects unsupported precision, stale snapshot claims, source-status inflation, already-repaired findings, arbitrary thresholds, and transfer claims not supported by the cited artifact. Use the accepted dossiers as criticism to audit, not text to paste wholesale.
## Public-log redaction

Exact local originals are retained outside Git. This public copy replaces the user home-directory prefix with `[REDACTED_HOME]`; see [`public-redaction-ledger.json`](public-redaction-ledger.json).

