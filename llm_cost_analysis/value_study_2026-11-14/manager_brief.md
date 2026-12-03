# Funding LLM correction selectively

**The correction workflow can make a substantial difference, especially for Greek, mixed columns, damaged text and mathematical labels. Its value varies by page; language and date alone are too crude for deciding what to fund. Some visible column-order gains are attributable to export behavior and should be addressed before buying more correction.**

The pilot collected 72 usable paired pages from 12 editions. A deeper check used 60 short image-derived reference passages, including 40 of the randomly selected pages. On those 40 passages, normalized matched-span error was about 9.8% in annotation export order, 6.2% after granting the original local OCR block grouping, and 0.6% in current edition text. In the closest available check of the LLM itself—29 passages with archived first-round outputs—the corresponding grouped-OCR and archived-output figures were 3.88% and 0.29%.

These are exploratory results from short, unblinded assistant references, not full-edition accuracy estimates. Eight randomly selected pages could not be scored reliably, including difficult notation and early type. Current edition text can include subsequent curation, and the exact historical OCR inputs are not reconstructed.

The useful distinction is the kind of failure:

- **Greek recognition:** Oxford’s sampled Greek passages show large gains, but a fluent edition passage still omits a printed angle-equality step. Readability and fidelity require separate checks.
- **Reading order:** In Strasbourg 1566, much of the apparent error comes from mixed columns. The local TEI exporter sorts all lines vertically, while the correction input path preserves blocks. Live TEI shows the same interleaving pattern; the exact deployed code revision is not verified. When the comparison grants the known OCR block grouping, the measured error falls from 32.4% to 3.8% before LLM correction; the edition is 0.6%. Layout repair may reduce what needs paid regeneration, but a complete alternative workflow has not yet been validated.
- **Mathematical content:** Latin and French can be readable while containing wrong labels, numbers or symbols. Later Latin should not receive a blanket exemption. Paris 1685 demonstrates both almost unchanged prose and an important numerical repair elsewhere.
- **Correction risk:** Lyon 1603 prints “Quadrat. AL. 4”; an archived first-round LLM output and the current edition say “¼”. Mathematical output needs review against the scan.

**Do not use OCR confidence as the only gate.** Below 0.95 selects only one of the 40 scored random windows and captures one of nine substantial local recognition gains after grouping OCR blocks (at least five fewer character edits and a five-point reduction in the passage error percentage). Below 0.98 selects 21 and captures six. A combined rule using confidence rank plus script/layout priorities performs better in this pilot, but it was designed on the same data and needs a held-out trial before promising savings.

For a new **500-scan-image edition**, historical machine-cost planning ranges are:

| Funding scope | OpenAI | Fable |
|---|---:|---:|
| Audit existing OCR/output | $0 new correction | $0 new correction |
| Correct 25% of images | $8–30 | $18–123 |
| Correct 50% of images | $16–60 | $37–247 |
| Correct every image | $33–120 | $73–493 |

The providers are alternatives. Selective fractions are budget scenarios, not established safe savings. Difficult selected pages may cost more per page. Staff review, engineering and retries are additional; the ranges are not caps. This study does not establish that one provider gives better output.

**Recommended commitment:** first preserve correct block order in the annotation export, then fund a selective stage with script and layout overrides, image review of mathematical changes, and a random audit of skipped pages. Expand to full coverage where that audit finds material misses or where the research use requires complete faithful text. Preserve OCR, raw LLM output and curated text separately.

The Elements catalogue contains 21 Greek-containing parent editions, including 20 mixed-language editions. Twelve are flagged as having open facsimiles; five have verified complete counts totaling 3,174 scan images. These are catalogue counts, not the remaining correction backlog, and should not be multiplied into a new funding request without checking what is already done.

See `report.pdf` / `report.html` for graphs and 15 image-backed examples with Huma-Num links; `reference_review.html` exposes every reference passage, matched span and exclusion.
