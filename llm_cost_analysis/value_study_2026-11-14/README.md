# LLM correction value pilot — 14 November 2026

Start with [report.html](report.html) (self-contained, charts and image-backed examples), [report.pdf](report.pdf) (22 pages), or the editable prose in [report.md](report.md). The separate [review packet](review_packet.html) displays all 78 page pairs and archived outputs; keep its local `data/` folder alongside it.

## What is established

The code audit found a major confound: annotation TEI globally sorts lines and can interleave columns, while the LLM input conversion retains blocks. See implementation_audit.md; such ordering differences must not all be credited to LLM recognition. The inspected examples show substantive repairs to Greek, column order, geometrical labels, numerals and degraded prose. They also show an incorrect numerical reading in an archived first-round output. Sixty short image-derived reference passages (40 probability pages) now provide a separate exploratory accuracy check; see reference_review.html. A single global OCR-confidence cutoff misses useful examples, including high-confidence Latin. The pilot supports a selective workflow with script/layout overrides and audits; it does not provide a calibrated production cutoff or a corpus-wide accuracy-improvement estimate.

There are 72 usable pairs across 12 editions: 48 probability pages and 24 confidence-selected challenge/control pages. Six additional Strasbourg 1564 pairs are missing-baseline diagnostics. The 208 OCR probes include 190 nonempty scored baselines. Archived first-round outputs exist for 48 selected pages across eight editions. Fifteen purposive examples received image-backed qualitative review; this is an unblinded assistant pilot, not independent human ground truth.

## Files

- `page_measurements.csv`: 78 pairs, exact source URLs, confidence and change measurements. A change percentage is **disagreement, not accuracy gain**.
- `edition_summary.csv`: four-page probability medians and provisional edition-level priorities; 13 editions including the missing-baseline diagnostic.
- `confidence_policies.csv`: five global-cutoff simulations. Benefit recall is intentionally blank because it was not measured.
- `reviewed_examples.csv`: 15 image-backed assessments, including low-benefit prose and a wrong numerical reading.
- `budget_scenarios.csv`: four illustrative scopes for a new 500-image edition. Selected fractions are assumptions; staff costs are unpriced.
- `reference_window_scores.json`, `reference_window_tables.json`, `reference_window_summary.json`: normalized matched-span errors, block-grouping sensitivity and exploratory selection policies.
- `reference_windows/`: fixed scan crops, assistant references, exclusions, original drafts and a reference revision log.
- `reference_review.html`: inspect all 60 scored references and 12 excluded locations.
- `implementation_audit.md`, `implementation_audit.json`, `implementation_sources/`: inspected local exporter/corrector paths and hashes; deployed revision unverified.
- `manager_brief.md`: editable short decision memo.
- `pilot_pairs.json`, `confidence_probes.json`, `source_audit.json`: frozen source/selection records.
- `archived_rounds.json`: exact Git revision/path/hash for 48 recovered output files.
- `data/`: public TEI/image snapshots and archived first-round Markdown. Baselines are current annotation snapshots, not guaranteed exact historical correction inputs.
- `evidence_sha256.json`: content hashes for XML, scans, Markdown and the principal JSON manifests.
- `study_design.md`: original protocol; the report documents adaptations and the narrower claims actually supported.
- `cohort_counts.json`: catalogue cohort counts, not a remaining-work inventory.

The budget rates are reused from `../report_2026-11-14/analysis_summary.json`. No new paid correction was run. OpenAI and Fable are alternative routes; this pilot does not compare their output quality.

## Rebuild

Run from the repository root. The collector reuses cached evidence. To refresh, copy this dated study to a new folder and adjust its paths; do not silently overwrite the frozen sample. Network access is needed only for missing cached source files.

1. `python3 llm_cost_analysis/value_study_2026-11-14/scripts/collect_pilot.py` — collect/cache public sources.
2. `python3 llm_cost_analysis/value_study_2026-11-14/scripts/prepare_review.py` — recover Git intermediates and prepare fixed image-band packets.
3. `python3 llm_cost_analysis/value_study_2026-11-14/scripts/prepare_cases.py` — reproduce the already recorded case assessments/crops; it does not automatically adjudicate quality.
4. `python3 llm_cost_analysis/value_study_2026-11-14/scripts/analyze_pilot.py` — calculate change proxies, confidence simulations, cluster bootstrap and charts. Requires numpy, scipy, rapidfuzz, matplotlib and Pillow.
5. Run `scripts/prepare_reference_windows.py` only to reproduce frozen window locations, then `scripts/score_reference_windows.py` with scientific Python to reproduce the already supplied image-reference scoring and two additional figures. References are manual inputs, not automatically generated.
6. Run `scripts/build_report.py` with the bundled Python (reportlab and Pillow) — rebuild HTML/PDF/Markdown and evidence hashes. Uses system Arial Unicode/Arial Bold fonts.
7. Run `scripts/export_tables.mjs` with the bundled Node and `@oai/artifact-tool` dependency link — export CSVs from `analysis_tables.json` after the report adds provisional edition priorities.

Cost-scenario assumptions and image-backed case assessments are explicit frozen inputs (`budget_scenarios.json` and `review_cases.json`). The case preparation script contains the qualitative assessments for review/editing. Changing an assessment is a research judgment, not a new measurement.

## Limits that matter for decisions

Current edition text may include manual curation, and annotation text may override original OCR. Archived `round-01.md` files match the corrector's output convention, but exact historical input versions, page/provider attribution and prior edits are not reconstructed. Missing baselines are not treated as successes. The window rates use optimistic best-span matching and unblinded assistant references, with exclusions concentrated in difficult material. No full-page CER/WER, net benefit rate, review-time saving, model superiority, or cost per successfully improved page is claimed. Confidence values are not calibrated accuracy probabilities and can be absent, based on only the first ALTO string, or set to 1.0 after edits/import.
