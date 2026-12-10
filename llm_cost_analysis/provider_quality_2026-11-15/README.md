# Fable versus OpenAI: observational transcription-quality audit

Collected 15 November 2026; completed 16 November. The folder date records the start of collection.

## Read the results

- [Illustrated report (PDF)](output/pdf/report.pdf): 12 pages, four graphs, nine image-backed examples.
- [HTML report](report.html): full narrative, tables, graphs and links.
- [Manager brief](manager_brief.md): concise funding interpretation.
- [Evidence review](review_packet.html): all 34 scored excerpts and six Venice diagnostic anchors, images, exact references, matched spans and full historical output.
- [Markdown report](report.md): editable text version.

**Conclusion:** the later Fable workflow clearly improves the inspected Venice examples. This study does not establish general Fable superiority over OpenAI. Both providers agree closely with short readable prose references. The comparison is observational, configurations and editions differ, and first imports may contain prior human edits. No new correction runs were submitted.

## What was measured

The strongest raw comparison contains 14 excerpts from four editions: Fable 0 normalized edits / 845 characters; OpenAI 0 / 569. The extended comparison contains 29 excerpts on 26 scan images across seven editions, adding first-import artifacts. Five separately labeled confidence controls bring the review archive to 34 excerpts on 31 images. These are short, unblinded assistant reference windows, not expert gold, whole-page CER, or an estimate of a causal provider effect.

Six Venice anchors are post-hoc diagnostic selections from previously sampled crop regions: the earlier OpenAI directory output has 21 normalized edits in these anchors and the later Fable page-by-page output has zero. The mode/provider/date confound prevents a model-only attribution. Difficult early-Latin passages were not retroactively declared fully scoreable.

## Evidence files

- `server_rule_audit.json` and `data/*/annotations.json`: public annotation histories for 28 cost-study datasets. No correction-provider rule was found in these histories. URLs and hashes are recorded.
- `mixed_attribution_audit.json`, `inputs/mixed_import_status/`, `inputs/status_history.diff`: import/status joins for 13 mixed editions; page-level provider assignment remains unresolved. Do not infer page allocation from request counts.
- `output_inventory.json`: 3,116 preserved numbered page artifacts in nine Git snapshots, including both Venice runs. Artifact counts are not unique scan counts or costs.
- `data/<edition>/<provider>_<commit>/`: historical page text and status snapshot. Basel's status document did not yet exist; the explicit unedited-Fable commit message supplies provenance.
- `basel_page_alignment.json`: best whole-page matches plus image checks for four Basel references. Original Basel files total 602 versus today's 599 scans; only individually checked aligned pages were scored.
- `new_sample_manifest.json`, `inputs/new_references.json`, `inputs/new_exclusions.json`: seeded page sampling, new image references and diagram-plate exclusion.
- `window_scores.json`, `edition_results.json`, `analysis_summary.json`: scores and counts. `window_adjudication.json` records the small mismatches.
- `reference_revision_log.json`: unblinded scan rechecks and representation fixes after disagreements. Source transcriptions were not changed.
- `venice_anchor_scores.json`, `inputs/venice_diagnostic_anchors.json`: deliberately selected paired diagnostics, not population CER.
- `review_cases.json`, `review/crop_details.json`: example claims and focused, unaltered scan crops; the larger source crops remain available.
- `evidence_sha256.json`: SHA-256 hashes of frozen inputs, outputs and report files, excluding the manifest itself and Python caches.
- `validation.json`: final arithmetic, link, distance and PDF checks.

Huma-Num links show today's image/edition. Choose **Source = edition** or **annotation** in the viewer. The saved local Markdown / historical Git links identify what was actually scored; today's edition can contain subsequent edits. All page identifiers in this report refer to facsimile scan indices, not printed folio numbers.

## Rebuild

Run from the repository root. Analysis uses system Python with Pillow, NumPy, Matplotlib and RapidFuzz. PDF creation uses the bundled Codex Python with ReportLab and Pillow. Existing sibling studies are required for reused reference windows and example source crops; scored artifacts and all review images are also frozen here for direct inspection.

```sh
python3 llm_cost_analysis/provider_quality_2026-11-15/scripts/score_sample.py
python3 llm_cost_analysis/provider_quality_2026-11-15/scripts/score_venice.py
MPLCONFIGDIR=/tmp/provider-mpl python3 llm_cost_analysis/provider_quality_2026-11-15/scripts/analyze.py
python3 llm_cost_analysis/provider_quality_2026-11-15/scripts/prepare_evidence.py
/Users/mia/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3 llm_cost_analysis/provider_quality_2026-11-15/scripts/build_report.py
python3 llm_cost_analysis/provider_quality_2026-11-15/scripts/validate.py
```

`score_sample.py` carries the normalized exact semiglobal alignment functions extracted from the preceding value study. An independent RapidFuzz check validates every stored alignment distance. Prefix/suffix are free, so the score is optimistic about placement and does not measure whole-page omissions or insertions. Greek conjunction abbreviation expansion is an evaluation choice; it is not a modification to a transcription.

Optional source recovery, **not necessary to view or rebuild the frozen report**:

```sh
python3 llm_cost_analysis/provider_quality_2026-11-15/scripts/audit_sources.py
python3 llm_cost_analysis/provider_quality_2026-11-15/scripts/recover_outputs.py
python3 llm_cost_analysis/provider_quality_2026-11-15/scripts/fetch_sample.py
```

These read public Huma-Num metadata/images and local Git; they never submit LLM jobs. Cached annotation/image files are reused. Re-running against a future Git checkout or changed server will not recreate the same current-source state without the frozen files. Cost illustrations use the preceding report's historical cross-edition planning values, not current vendor price claims.

No application code or source transcription was edited. No commit or push was performed for this report.
