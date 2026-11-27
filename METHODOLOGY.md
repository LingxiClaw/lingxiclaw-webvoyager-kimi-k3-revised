# Evaluation methodology and evidence provenance

The score is calculated from the supplied `kimi-k3` folder. The submitter describes it as a result from another computer. The evaluation uses Lingxi's Browser Operation V2, the product team's Kimi K3 identifier `ydy-kimi-K3`, four concurrent tasks and a budget of 40 counted browser host calls per execution. A batch can contain several primitive actions. The recorded external judge is `ark / doubao-seed-2-0-pro-260215`. The input bundles contain selected screenshots for 610 tasks.

## Task selection and changes

The evaluated file retains 615 of 643 canonical task IDs across 15 websites. After trimming outer whitespace, 118 retained questions differ from the canonical wording. Compared with the earlier 615-task baseline, 30 questions changed. The exact evaluated JSONL matches the dataset SHA-256 in the supplied manifest. All 615 task IDs, site names, starting URLs and normalized prompts match their execution records.

- Booking--5 replaces an expired October 2026 stay with January 14–17, 2027.
- Amazon--4 allows the cheapest visible used offer with its exact condition when no Used – Good Nintendo Switch Lite offer is visible.
- Amazon--12 requires a qualifying listed product with its rating, count and link. A top review is required when publicly visible.
- Amazon--1 ends after identifying a qualifying size and verified price. The original cart action is omitted.

These changes affect both feasibility and acceptance criteria. [Canonical questions](datasets/original-643.jsonl) · [Earlier baseline](datasets/baseline-615.jsonl) · [Evaluated questions](datasets/evaluated-615.jsonl) · [Question comparison and exclusions](dataset-comparison.json)

## Evidence limitations

The supplied archive has the same per-task browser evidence, frozen judge inputs and judge decisions as an earlier collection assembled from two executions. Recorded timestamps differ. All 615 frozen input bundles match their browser-evidence file hashes, but their historical hashes for `lingxi_response.json` do not match the supplied response files before publication redaction. The task outcomes can be recounted from this archive; the records do not independently establish a fresh single-pass execution. The score is submitted as a self-reported adapted-set result, with these limitations available for comparison.

The public run directory preserves the supplied structure, including execution and scheduler logs, task-level records and screenshot attempts. Text is processed for local workstation paths, account identifiers, credential patterns and inline images. Standalone PNG contents are preserved. Original-byte and public-byte hashes are listed in [the file inventory](evidence-lineage.json).
