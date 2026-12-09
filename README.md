# hebrew_diacritized
A corpus of diacritized Hebrew texts (טקסט מנוקד)

## Annotation convention

Preserve the letters as written, including the extra ו and י in modern full
spelling (כתיב מלא). Correct niqqud by changing marks only; do not convert words
to their dictionary/defective spelling, modernize older texts, or regularize
valid alternative readings merely because they are less frequent.

Corrections retain the existing text, punctuation, whitespace and line endings.
New multi-mark clusters use the legacy order (dagesh, shin/sin dot, vowel), so
both the original Nakdimon reader and the order-tolerant v2 reader can use them.
There is no whole-corpus NFC rewrite in this pass.

## Quality records and quarantine

`qa/2026-12-09/` records reviewed corrections and source hashes. These are
annotation decisions for specific contextual occurrences, not replacement rules
to apply to every matching word. The review is a bounded quality pass, not a
claim that every remaining label is correct.

`quarantine/incomplete_niqqud/` preserves four original automatic-source stories
whose annotation is entirely or substantially missing. Their bytes are unchanged;
their previous paths and hashes are in `qa/2026-12-09/quarantine.json`. They were
moved out of the original Full recipe and v2 training directories because an
undotted passage otherwise teaches absence of marks as if it were annotated.
They can return after reviewed annotation, with source text preserved.

Do not include `qa/` or `quarantine/` when assembling labeled training data.
Validation and test texts are separate from the training-label corrections.
