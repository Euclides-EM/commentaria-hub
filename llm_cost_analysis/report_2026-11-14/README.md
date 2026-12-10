# LLM correction cost report

Analysis date: 2026-11-14.

- report.pdf: designed 12-page report with seven figures.
- report.html: standalone version, including a searchable table of all 360 forecast rows.
- edition_forecasts.csv: full-edition ranges where page counts exist; per-100-image rates otherwise. Parent/volume rows must not be summed together.
- observations.csv: 33 usable provider-edition observations, with denominator status and quality features.
- scan_quality.csv: visual rubric grades and automated clarity for all 28 sampled editions.
- model_comparison.csv, correlations.csv, sensitivity.csv, paired.csv, exclusions.csv: audit tables.
- scan_sample_manifest.json and scan_samples/: exact image evidence.
- figures/: standalone PNG/SVG plots.

Rates are in USD, based on the historical page-by-page workflow. OpenAI is estimated API-equivalent spend for GPT-5.6 Sol at Standard short-context prices. Provider page denominators are frequently inferred from request counts. The budget bands are exploratory leave-one-parent-edition-out error bands, not guaranteed prediction intervals. No measured transcription accuracy or directory-mode cost comparison is available.

Reproduction: inputs/ freezes the catalogue, cost table, provider-count evidence, status document and parsed usage snapshot; input_checksums.json records SHA-256 hashes. scripts/ contains the statistical analysis, image scoring, CSV export and report builder. The statistical analysis uses NumPy, pandas, SciPy, scikit-learn, matplotlib, Pillow and OpenCV; the PDF builder uses reportlab. See the script headers for runtime paths used in this environment. Original source tables are not overwritten.
