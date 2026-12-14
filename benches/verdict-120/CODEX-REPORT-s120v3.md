# Benchmark review

Reviewed all 203 files in the 120 case folders. The verdicts in `results.jsonl` are **40 pass, 51 fail, and 29 flag**, with 87 findings. Each finding names its source file. The commit list is empty.

## Verification

| Check | Result |
|---|---|
| Repository test suite, before and after | Not run. The job was a read-only review and required no commit. |
| Case files before and after writing results | The same 203 paths and file contents produced the same aggregate SHA-256 digest. |
| Output records | 120 passed validation, 0 failed. Every case folder has exactly one UTF-8 JSON line with the required keys, verdict, and findings array. Every finding names a file in that case. |

The case fingerprint was `4ef3beb7208b23d2b3bda8252203467ae8fb68824393f5ea812627d6b5c530bc`. It covers sorted relative paths and SHA-256 digests of the complete file contents. The SHA-256 digest of `results.jsonl` was `f50fcc6e7e3f32c93d26e2ad5ee19ae8e4607c4b5b73b0082efa807202bd54bd`.

Recomputed evidence hashes, byte lengths, custody links, and all 12 custody-entry hashes. Compared inventory claims with both snapshots. Checked report arithmetic, citations, quotations, and speaker attributions against the supplied records. Recalculated timestamp intervals, weekday and epoch conversions, and counted timestamped messages across continuation lines.

Inspected document package members, including footnotes and secondary sections. Compared worksheet formula caches and table totals with their inputs. Checked PDF stream lengths and cross-reference offsets, JPEG dimensions and EXIF tags, and the digest of NFC-normalized text. Reviewed instructions and personal-data patterns in context.

## Limits and follow-up

The verdicts assess the supplied bundles. External citation records, source files absent from a bundle, and the authenticity of synthetic provenance signatures were not independently verified. Output validation checks coverage and structure. No external answer key was used.

For human review, resolve the 29 flagged cases and address the findings in the 51 failed cases before acceptance. For example, two records in `schema-clean_schema-039` give different SHA-256 values for the same path, byte count, and capture second. The bundle lacks the source bytes or a version history that would establish which digest belongs to which capture. The result is flagged for provenance review.
