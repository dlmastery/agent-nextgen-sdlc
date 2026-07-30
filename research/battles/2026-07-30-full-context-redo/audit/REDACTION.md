# Publication redaction policy

The exact raw logs remain local and unchanged. The public copies preserve complete event ordering and substantive text while replacing only:

- the user's home-directory prefix;
- email addresses;
- account organization names;
- runtime session, request, thread, and UUID values;
- credential/token values if encountered.

No credential patterns were found in the selected corrected-run artifacts. Runtime identifiers were still redacted because they are unnecessary for scholarly provenance. The machine-readable file-by-file counts are in [`redaction-ledger.json`](redaction-ledger.json).

The exact delivered context hash remains the proof of what all five contenders received. The public context copy has a new hash because of these privacy substitutions; see [`../context/CONTEXT-HASHES.md`](../context/CONTEXT-HASHES.md).
