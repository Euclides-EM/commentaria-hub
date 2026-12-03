# OpenAI vs Fable: consolidated report

16 November 2026. One editorial synthesis of the initial provider report, revised GT-focused report, and H–J addendum. This is a new output; all three source versions are preserved.

- [Illustrated report](output/pdf/openai-vs-fable.pdf): 12 pages.
- [HTML report](report.html): complete narrative, graphs, all ten owner-validated examples and three supplementary historical examples.
- [Manager brief](manager_brief.md).
- [Updated evidence review](evidence_review.html): exact historical outputs, owner scopes and the latest status of all 20 image-selected regions.
- [Editable report text](report.md).

## Synthesis rules

- Use all ten cumulative owner judgments, superseding the earlier seven-card summary.
- Update Q02 to a confirmed failure from H and Q13 to a confirmed failure from I. J validates the bottom two table rows in Q03 only.
- Exclude confirmed directory-mode outputs and the earlier directory-versus-pagewise comparison from quality conclusions.
- Evaluate each provider against its own scan; neither provider is the other’s GT.
- Keep diagnostic owner judgments, image-selected provisional checks, earlier prose excerpts and provenance metadata distinct. The sets overlap and must not be added into a new sample size.
- Keep Basel’s unknown historical settings explicit; its four challenge regions are sensitivity evidence.
- Preserve the owner's acceptance of historical notation and recoverable formatting. Retain the requirements for printed working and correct diagram/proof association.
- Do not turn selected case counts into provider error rates, or provisional scoped passes into whole-page certifications.

## Current counts

Ten owner judgments: four wrong (A, E, H, I), six accepted (B, C, D, F, G, J). Five claims per provider: OpenAI three wrong/two accepted, Fable one wrong/four accepted. These are deliberately selected claims, not random error-rate estimates.

Twenty image-selected target regions: 16 primary plus four Basel sensitivity regions. Primary OpenAI: six scoped passes/two failures. Primary Fable: six scoped passes/one failure/one partial check. Most positive checks remain provisional or only partly owner-validated.

Earlier prose counts remain nested background subsets: 14 raw excerpts; 29 extended; 34 with deliberately selected controls. They are not additional independent samples.

## Source versions retained

- `../report.html` and `../output/pdf/report.pdf`: first provider-quality report.
- `../challenge_gt_2026-11-16/report.html` and its PDF: GT-focused revision.
- `../gt_review_batch2_2026-11-16/addendum.html`: H–J findings.

`source_versions_sha256.json` records hashes of the source reports and evidence records. `validation.json` confirms they remain unchanged. `inputs/` contains the frozen summary and updated region records used by this synthesis. `evidence/` contains copies of all ten owner-reviewed crops and historical artifacts, plus three separately labeled supplementary cases. `evidence_sha256.json` hashes the consolidated output.

Huma-Num links show current image/context; exact assessed text is preserved locally and linked to its historical Git revision. Local reused artifact links remain relative to the original study folder, which is retained. No application code or source transcription was edited, no paid correction jobs were submitted, and no commit/push was performed.

## Rebuild

From the repository root, using the frozen source studies:

```sh
python3 llm_cost_analysis/provider_quality_2026-11-15/consolidated_2026-11-16/prepare.py
MPLCONFIGDIR=/tmp/provider-mpl python3 llm_cost_analysis/provider_quality_2026-11-15/consolidated_2026-11-16/figures.py
/Users/mia/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3 llm_cost_analysis/provider_quality_2026-11-15/consolidated_2026-11-16/build_report.py
python3 llm_cost_analysis/provider_quality_2026-11-15/consolidated_2026-11-16/validate.py
```

Preparation copies evidence and hashes its sources; it does not modify them. Analysis uses system Python with NumPy/Matplotlib; PDF creation uses the bundled Python with ReportLab and Pillow. Historical cost illustrations are carried forward as explicitly dated planning assumptions, not current vendor pricing or measured review-time savings.
