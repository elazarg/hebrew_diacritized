# Corpus-wide correction pass, 2026-12-10

Baseline: `28b8d99f3cd0ed245140dd487af3bb1f7ad6fc92`. Scope: all 2,033 TXT
documents, 4,073,317 Hebrew word occurrences. All original file paths remain.

`corrections.json` contains the accepted 15,275 mark-only spans in 671 files.
Offsets are Unicode code points in the original raw UTF-8 decoded text, including
CRLF. Original raw hashes bind those offsets; Git blob/newline-normalized hashes
are not interchangeable. Reapplication to changed bytes is intentionally rejected.

The full pass changes held-out labels (57 spans in 15 documents). Evaluation must
record the new corpus revision. This pass does not include model retraining.

## Evidence and limits

- `original-files.json`: complete baseline path/hash/role inventory.
- `corrections.json`: accepted edits, source/review hashes, explicit supersessions,
  independent-review overrides and identical duplicate handling.
- `evidence-index.json` and `evidence/*.gz`: exact original proposal, review,
  coverage and unresolved-disposition artifacts. Decompress to recover the bytes
  whose SHA-256 is recorded, including rejected candidates.
- `teacher-provenance.json` and `teacher-responses.jsonl.gz`: all 44 cached public
  Dicta response artifacts. Each JSONL row stores `file` and `raw_utf8`; encoding
  the latter as UTF-8 recovers the original cached file and its recorded hash.
- `model-coverage.jsonl`, `model-provenance.json`, `model-verification.json`:
  all-document scoring coverage and frozen model provenance. Confidence is not
  annotation correctness; the model is especially unreliable on older registers.
- `root-variant-coverage.json` and compressed domain coverage reports distinguish
  header screening from contextual review. All 8,533 variant headers were read;
  not every corpus word or model disagreement received manual linguistic review.
- `scan-artifacts.json`: digests of large local prioritization queues. These are
  reproducible scan outputs, not instructions to change their candidate words.
- `review-scripts/`: retained review helpers/builders, originally run from the
  superproject's `models/corpus-full` cache. They propose; they do not certify gold.
- `verification.json`: post-application raw-byte, parser, reader and evidence checks.
- `post-audit-summary.json` and `post-audit-issues.json.gz`: final structural scan.
  All 717 remaining flags match their original source positions; no new flags
  were introduced. These include retained Biblical notation and source defects.

All four incomplete stories received contextual annotation work but remain under
`quarantine/incomplete_niqqud/`, excluded from current training groups. Their
11,314 edits comprise 11,223 newly marked bare tokens, 90 existing-label repairs,
and one partially marked metadata token. There are 82 legitimate bare fragments
and 19 remaining unresolved bare tokens. The compressed source-adjudication
addendum supersedes three of the initial 22 withheld decisions; original records
are preserved rather than rewritten. Other source-letter/word-boundary defects
and uncertain historical conventions are explicitly retained.

Run from the parent Nakdimon repository:

```powershell
.venv\Scripts\python.exe -X utf8 research/corpus_quality/verify_full_pass.py
```

The verifier reverses every accepted span and recovers every original raw hash,
checks every corrected span with both parsers, encodes every changed document,
checks quarantine exclusion, and verifies the compressed evidence. These are
integrity guarantees, not proof that every linguistic label is correct.
