# Validation Report

**Run date:** 2026-07-30  
**Scope:** Local structure, publication-status markers, epistemic labels, selected source reachability, and adversarial review

## Automated local checks

- Markdown files checked: **8** before this report was created.
- Missing relative Markdown links: **0**.
- Both paper files contain `WORKING DRAFT` and `Not peer reviewed` markers.
- Label occurrences across Markdown at check time:
  - `EVIDENCE`: 55
  - `INFORMED HYPOTHESIS`: 18
  - `FRONTIER PROPOSITION`: 14
- Blocked-overclaim phrase scan returned no matches for the retired formulations checked.

## Selected source reachability

Direct retrieval on 2026-07-30 returned:

| URL | HTTP result | Interpretation |
|---|---:|---|
| `https://arxiv.org/abs/2310.06770v3` | 200 | Reachable |
| `https://metr.org/time-horizons/` | 200 | Reachable |
| `https://doi.org/10.6028/NIST.SP.800-218` | 200 | Reachable |
| `https://slsa.dev/spec/v1.2/provenance` | 200 | Reachable |
| `https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_20-115D.pdf` | 200 | Reachable |
| `https://doi.org/10.1109/TSE.1986.6312940` | 202 | DOI resolver accepted request |
| ACM DOI links sampled | 403 | Automated request denied; identifiers were verified separately through Crossref/primary artifacts, so 403 is not treated as evidence of a broken DOI |

## Adversarial gate

A fresh-context reviewer inspected both materialized drafts and maps. Verdict: **STOP / MAJOR REVISION for scholarly or preprint release**, while permitting internal working-draft status. Ten findings were recorded in [`adversarial-review-notes.md`](./adversarial-review-notes.md). The drafts were repaired for claim overreach and source-role confusion.

Two blockers remain intentionally open:

1. Each source record still needs an exact supporting quotation or page/table/clause pinpoint before scholarly release.
2. Proposed rejection criteria still need preregistered metrics, thresholds, populations, observation periods, and severe-tail decision rules.

## Repository state

The repository has no commits. All repository files are currently untracked; no commit, push, publication, or peer-review claim was made.
