# Full-context five-CLI hostile-review redo

**Run:** `agent-nextgen-sdlc-battle-redo-20260730T030619Z`  
**Captured:** 2026-07-30  
**Reviewed snapshot:** `d8eb88808868572ef27d7342a2a8ba4fd010b4d5`  
**Source HEAD at capture:** `26b01c66c383a5fb61de741edc2bfb729ef7c973`  
**Exact delivered context SHA-256:** `dcb415b61be7689c4a7e65369b655aa445f0fd32f2547ff14db12005e7ce12e1`

This is the corrected battle requested after the earlier run was rejected for insufficient proof that every CLI received the full context. Claude, Codex, Grok, OpenCode, and Antigravity independently reviewed one byte-identical context package containing the controlling brief, project and user context, snapshot provenance, and every current repository file.

## Results

All five contenders produced substantive A–J dossiers, reported the expected context hash, used current web research, and left their isolated review worktrees clean.

| Contender | Accepted attempt | Final dossier | Lead lens |
|---|---:|---|---|
| Claude | 1 | [final/claude.md](final/claude.md) | scholarly argument, requirements, formal methods, opponent corpus |
| Codex | 1 | [final/codex.md](final/codex.md) | empirical methods, causal inference, benchmarks, study design |
| Grok | 2 | [final/grok.md](final/grok.md) | security, correlated failure, assurance gaming |
| OpenCode | 2 | [final/opencode.md](final/opencode.md) | governance, law, labor, privacy, affected publics |
| Antigravity | 2 | [final/antigravity.md](final/antigravity.md) | systems architecture, human factors, resilience, novelty |

Failed first attempts are intentionally preserved. Grok and Antigravity exceeded the operating system's per-argument size limit. OpenCode's first invocation placed a variadic attachment flag incorrectly. Each was corrected without overwriting the failed logs.

## Artifact map

- [`context/`](context/) — public, privacy-redacted copy of the common context, per-agent tasks, and original/public hashes.
- [`raw/`](raw/) — minimally redacted complete stdout or JSONL event streams, stderr, readiness output, metadata, and failed attempts.
- [`final/`](final/) — reader-friendly final dossiers extracted from the raw logs.
- [`audit/attempt-classification.json`](audit/attempt-classification.json) — versions, adapters, attempts, classifications, and acceptance state.
- [`audit/output-audit.json`](audit/output-audit.json) — mechanical A–J/hash/substance checks.
- [`audit/semantic-and-source-audit.md`](audit/semantic-and-source-audit.md) — Hermes' independent qualification of reviewer claims.
- [`audit/redaction-ledger.json`](audit/redaction-ledger.json) — exact public-copy redaction categories and counts.
- [`final-synthesis.md`](final-synthesis.md) — audited cross-agent synthesis and release decision.
- [`artifact-manifest.sha256`](artifact-manifest.sha256) — checksums over the final public artifact set.

## Raw-log semantics

The exact captured bytes remain in the controller-owned local run. Public logs are minimally redacted for email addresses, organization/account information, runtime/session identifiers, and home-directory paths. Credentials were not found. The redacted public context therefore has a different checksum; both hashes and the reason are recorded in [`context/CONTEXT-HASHES.md`](context/CONTEXT-HASHES.md).

Reviewer dossiers are evidence of what each model argued, not authoritative findings. Legal, numerical, source-status, and transfer claims must be read with the independent audit.
