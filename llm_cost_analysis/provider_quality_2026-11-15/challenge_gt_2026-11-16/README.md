# Mathematics and complex layouts against ground truth

Revised study, 16 November 2026. This addresses the user's corrected question: evaluate each provider against its own source image, focusing on mathematics and complex layouts. Confirmed directory-mode artifacts and provider-versus-provider text agreement are excluded.

- [Illustrated PDF](output/pdf/report.pdf)
- [Full HTML report](report.html)
- [Manager brief](manager_brief.md)
- [Short verdict review cards](review_cards.html)
- [Seven owner-validated judgments](calibration_cards.json)

## Scope of the result

Seven provider-label-withheld cards were judged in chat by the edition owner. Two OpenAI readings are wrong: an altered prime and omitted mathematical working. Five readings are accepted: one OpenAI radical reading and four Fable examples involving grouping, notation, a ratio label and named historical signs. These are selected, scoped judgments, not error-rate samples.

A separate image-first screening pool contains 60 images, with 20 locked target regions across five editions. Sixteen regions use primary individual-page round artifacts; four unedited Fable Basel regions are a sensitivity cohort because original settings are unknown. Provisional checks and unresolved cases remain separate from owner validation. No claim of whole-page accuracy, general Fable multiplier, causal provider effect, or language/year interaction is made.

The dated report in the parent directory answers an earlier, broader prose/workflow question. Its directory-run comparison and easy-prose scores are not used as evidence for this revised question.

## Main records

- `DESIGN.md`: question, evaluation units, exclusions and owner-calibrated criteria.
- `screening_manifest.json`: seeded page pool fixed before image inspection.
- `screening_classification.json`: image categories assigned before opening sampled model output.
- `selected_challenges.json`: targets locked after image screening, before sampled-output inspection.
- `provisional_image_gt.json`: assistant image-derived reference features. These are provisional, not expert gold.
- `gt_revision_log.json`: corrections/limits to provisional references; owner decisions override unsupported normalization assumptions.
- `challenge_assessments.json`: scope, artifact hashes, checks, uncertainty and validation status for all 20 regions.
- `calibration_cards.json`: exact claims, scan hashes, historical-output hashes, owner replies and their limited scope.
- `challenge_summary.json`: arithmetic behind the report.
- `pool_images/`, `screening_contacts/`, `challenge_crops/`, `cards/`: original previews and unaltered crop content, with displayed enlargements for legibility.

A “scoped pass” means no material error found in named inspected features. It never means the entire region/page is certified. In particular, full root scope, every intermediate calculation and diagram/proposition association can remain unvalidated. The owner accepts formatting and approximate glyphs where meaning is preserved, but rejects omitted printed mathematical working even if the final answer is retained.

## Review without transcription

Open `review_cards.html`. Each card shows a scan crop, a short AI excerpt, and Right / Wrong / Cannot tell buttons. Provenance and provisional reference notes can be revealed after judging; full historical output is expandable. Ratings stay in local browser storage. Download the judgments as JSON or use “Show judgments as text”. Nothing is sent to any server. Every judgment must retain its scope to the displayed features; short excerpts cannot certify omitted text elsewhere.

Historical artifacts are read from the parent study's frozen files. Huma-Num links show current scans/text, which can include subsequent curation; they do not replace the exact saved model artifact. Source transcripts and application code were not edited. No new correction jobs were submitted. The report was not committed or pushed.

## Rebuild from frozen evidence

From the repository root:

```sh
MPLCONFIGDIR=/tmp/provider-mpl python3 llm_cost_analysis/provider_quality_2026-11-15/challenge_gt_2026-11-16/analyze_challenges.py
/Users/mia/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3 llm_cost_analysis/provider_quality_2026-11-15/challenge_gt_2026-11-16/build_gt_report.py
python3 llm_cost_analysis/provider_quality_2026-11-15/challenge_gt_2026-11-16/validate_gt.py
```

Analysis uses system Python with Matplotlib, NumPy, Pillow and RapidFuzz. PDF creation uses the bundled Python with ReportLab/Pillow. The initial network scripts `prepare_pool.py` and `fetch_diagnostics.py` read public image previews; they do not call LLM services. Re-running `prepare_pool.py` resets its manifest, so preserve the frozen classified/selected records and owner judgments before rebuilding source collection. All raw artifacts remain in the parent study's `data/` folder.
