# Public release byte verification

`sources.sha256` is the historical manifest as published; its bytes have not
been replaced. Against the public Git tree at `557dd6e`, 198 of its 230
entries match and 32 differ; none are missing. The public files alone cannot
establish the exact edit or source revision responsible for each mismatch.
A path sanitization difference is explicitly documented for a separate
archive comparison in `sources.md`; do not extrapolate it to all 32 entries.
A checksum mismatch does not establish tampering.

`public-evidence.sha256` records the bytes shipped in that pinned public tree,
for the same 230 paths. It is not independent evidence of source provenance.
Run `sha256sum -c public-evidence.sha256` to check those public bytes. The
historical mismatches are listed in `historical-mismatches.txt` so they stay
visible. To reconcile each one, compare against the original input and record
its exact revision and any transformation; do not replace the historical hash.
