# What does LLM correction actually buy?

14 November 2026 — first empirical pilot

## The decision

Archived LLM outputs show substantial local recognition gains, but some striking Annotation-versus-Edition differences come from how TEI exports column order. Preserve correct block order before using those differences to justify LLM spending. The evidence supports selective correction with safeguards, rather than a language/year exemption or a confidence-only gate.

- Greek and mixed-script pages show striking repairs in the inspected passages. Oxford 1703 and Strasbourg 1566 annotation TEI also interleave columns. Local export code sorts all lines by y/x position; this can manufacture a reading-order problem that is absent when the original blocks remain grouped. Do not credit all of that difference to the LLM.

- Latin is not a uniformly low-value category. Mathematical letter labels, omitted passages and damaged type matter in Paris 1566, Pesaro 1572, Lyon 1603, Antwerp 1654 and Glasgow 1756. The two later Latin examples are counterexamples to a blanket “after 1650 is fine” rule.

- Within-edition variation matters. Paris 1685 scan 21 has already readable prose, while scan 362 needs corrections to 3:1, 96 sides and 223:71. London 1570 also contains both relatively clean and badly degraded samples.

- A corrector can introduce a plausible, serious error. Lyon 1603 scan 64 prints “Quadrat. AL. 4”; the archived first-round output and current edition say “¼”. Increased readability is not a certificate of mathematical fidelity.

- Confidence-only triage is not justified by this pilot. A 0.95 cutoff selects about 3% of scored probes, yet high-confidence controls contain image-supported word, label and reading-order repairs. Confidence should be calibrated within OCR model and script, combined with page-risk signals and random audits.

## What was examined

Collected 78 paired scan pages across 13 editions: 72 usable comparisons from 12 editions, plus six missing-baseline diagnostics from Strasbourg 1564. There are 48 stratified probability pages (four per usable edition), 12 deliberately low-confidence challenge pages and 12 high-confidence controls.

Each edition was divided into four page-index quarters. A fixed edition-specific random seed selected four candidate pages in each quarter. One per quarter entered the probability sample. The other 12 candidates supplied the lowest- and highest-confidence content-page controls. Covers and blanks were eligible. The 208 confidence probes include 16 empty-baseline Strasbourg pages and two additional pages without recognized core text; 190 have a usable nonempty scored baseline.

Recovered archived round-01 Markdown for 48 selected pages across eight editions from two Git snapshots. They show that specific repairs—and the Lyon numerical error—already exist in a first-round LLM artifact. They do not reconstruct the exact historical OCR inputs, prompts, retries or provider used on each page.

The 15 image-backed examples are a purposive, unblinded assistant review, not a second-reader gold standard. Fixed upper-middle image bands were inspected across all sampled editions; selected cases received closer image checks. No claim is made that every word on the 72 paired pages has been adjudicated.

Basel 1562 was replaced because the current dataset had no usable OCR annotation. Strasbourg 1564 was retained as a missing-baseline diagnostic and Paris 1566 added as a replacement. Neither missing baseline is counted as a successful correction from zero. Oxford scan 360, the original convenience example, remains outside the probability sample.

## Direct checks against the scans

Added a second layer: 60 short scan-derived reference passages, including 40 of the 48 probability pages. References contain 5,737 normalized characters overall; the probability subset contains 3,983. Twelve locations remain unscored, including all six Venice windows, difficult historical calculations, an ink-filled passage, a clipped Greek region, show-through and an endpaper. The exclusions concentrate in difficult material and prevent a whole-corpus accuracy claim.

Against the unblinded assistant references, normalized matched-span error in the probability subset falls from 9.8% in serialized annotation order to 6.2% after granting the known local OCR block grouping, and to 0.6% in current edition text. Against the grouped baseline, 30 of 40 windows have fewer character errors and ten have the same count. These are short regional measurements, not a claim that every changed page improved or that an edition is 99.4% accurate.

The closest available check of an LLM intermediate is the 29 probability windows with archived first-round files: 3,118 normalized reference characters, with OCR error 4.94% in serialized order, 3.88% after local block grouping, and archived-output error 0.29%. Current edition text has the same aggregate error count in this subset. This is evidence that the observed local gains are already present in archived outputs, but exact historical OCR inputs and page/provider attribution remain unverified.

The contrast by edition is useful but preliminary. The sampled Paris 1685 prose windows change from 0.3% error to 0%; Glasgow 1756 from 1.6% to 0.3%; Antwerp 1654 from 7.6% to 1.0%. Oxford’s three scorable Greek probability windows change from 63.3% to 5.7%. The Greek estimate is especially sensitive to tiny references, script and layout; do not extrapolate these percentages to entire books.

A new failure case reinforces the fidelity distinction: Oxford scan 112 becomes much more readable, but the current edition omits a printed equality clause concerning angles BKZ and ZKG. It is a workflow-level omission; no raw intermediate isolates its origin. The separate Lyon 4-to-¼ error is present in an archived LLM output.

## Window method and layout

Window locations were fixed from OCR geometry near 35% of page height, before inspecting the paired text in this second pass. Oxford targeted the Greek column where present. The reference is a readable subspan in that crop; clipped or uncertain edge text can be omitted. Length and eligibility therefore vary. Earlier broad image/text inspection makes the assessment unblinded. Manual reference revisions after scan reinspection are preserved in a revision log; this is not independent expert ground truth.

For each reference, an exact semiglobal Levenshtein alignment selects the best matching span in each page’s body text. Prefixes and suffixes are free. Matching ignores whitespace, punctuation, case, long-s, ligature variants and combining marks, but retains letters, numbers and selected mathematical operators. Margin/footnote blocks are removed so their placement does not masquerade as body-text corruption. Minor call-letter and historical-spelling discrepancies can remain. Best-span matching is optimistic: repeated wording or omissions can find a different near match. Stored spans are available for inspection.

Code audit: ocrflow/pkg/tei/from_alto.go flattens all ALTO lines and sorts them by y/x before emitting TEI. Live XML alternates source-block line IDs in the same pattern. The corrector’s ALTOToMarkdown path preserves block contents instead. Thus part of the visible difference is consistent with an export-order artifact, not recognition requiring an LLM. The exact deployed server revision is not established. The block-level counterfactual matches the same reference against its OCR block instead of the interleaved page stream. It grants the known block grouping and does not implement or validate a complete layout-repair system. In Strasbourg 1566, error falls from 32.4% in page order to 3.8% within the selected blocks, before any LLM correction; edition text is 0.6%. Oxford remains much worse even within blocks (53.8% versus 63.3% in page order), indicating substantial recognition problems beyond ordering.

## Reference-based selection check

For an explicit exploratory target, define a substantial local gain as at least five fewer normalized character edits and at least a five-percentage-point reduction in the selected passage. Nine of the 40 probability windows meet it after comparing against grouped OCR; 13 meet it against serialized annotation order. This is a chosen regional threshold, not an adjudicated whole-page usefulness label; one repaired mathematical letter can matter despite failing it.

A global page-mean cutoff below 0.95 selects 1/40 scored probability windows and catches 1/9 substantial recognition gains. Below 0.98 selects 21/40 and catches 6/9. Below 0.99 selects all 40. The confidence-versus-recognition-gain correlation is weak (rho 0.17); the sample is too small and selected for a deployable calibration.

A candidate rule combining the bottom confidence quartile within each edition with priority treatment for the two Greek/mixed-column editions and Lyon’s difficult layouts selects 14/40 and catches 7/9 recognition gains. This is a post-hoc rule designed on the same pilot, so the comparison is optimistically biased. It motivates a held-out trial; it does not establish a 65% safe saving. It still misses two substantial recognition gains, and unscored difficult regions must not be counted as safe skips.

The decision implication is to first preserve block order in the TEI export before paying to regenerate every readable word, then reserve LLM correction and review for recognition failures, script mismatch, damaged passages and mathematical content. Validate any selection rule on unseen editions, including high-confidence controls and the difficult excluded categories.

## Confidence

The code exports each line’s first ALTO String WC as a TEI certainty degree, rounded to three decimals. If a line has multiple strings the function logs a warning but still reads the first; this is not an aggregate of all words. WC=0 is omitted. Imported ground truth and edited line content can be assigned 1.0. These scores are OCR self-assessments, not calibrated probabilities that text is correct.

The study computes a character-weighted mean over scored core lines, the tenth percentile of line confidence, confidence coverage and the fraction of scored characters on low-confidence lines. Missing scores stay missing; they are never treated as perfect. A page mean can hide local errors or an entire misread script.

Across the 48 representative pages, lower confidence is only weakly associated with more textual disagreement: Spearman rho 0.11, edition-cluster bootstrap 95% interval −0.21 to 0.43. This measures confidence versus change, not versus true correction benefit. There are only 12 edition clusters.

Oxford illustrates model dependence: on scan 338 the Catmus annotation has mean confidence 0.986 despite badly garbled Greek; the alternative Greek OCR has confidence 0.907 and is also badly degraded. A low score can flag that alternative, but a high score from another model does not validate the page. Both must be checked against the image.

The cutoff simulation below is exploratory. Probe fractions weight editions equally and describe this selected pilot, not the whole catalogue. Large change means at least 10% normalized character disagreement; it is not a useful-correction label. One of the 29 large-change probability pages is a marbled endpaper with spurious OCR. Excluding pages with fewer than 100 OCR characters leaves 28 large-change pages, of which only one passes the 0.95 gate.

## Funding choices

These are incremental machine-cost scenarios for one new 500-scan-image edition. OpenAI and Fable are alternative routes, not costs to add together. Historical planning rates from the preceding cost study are OpenAI $0.065–$0.240 per corrected image (typical $0.125) and Fable $0.147–$0.987 (typical $0.381). OpenAI is the earlier API-equivalent Standard estimate for recorded GPT-5.6 Sol runs; Fable is reported run cost with an unresolved underlying model version.

The 25% and 50% scopes are assumptions, not measured savings from a validated triage policy. Difficult selected pages may cost more than average. As a sensitivity, multiply the targeted machine budgets by 1.5 for a higher average cost per selected page; this factor is illustrative and unvalidated. Human review, OCR preparation, engineering and future retries are not priced here. The ranges are planning bands from limited historical runs, not guaranteed caps.

For a manager, the preferred staged commitment is: audit and establish eligibility; fund targeted correction with high-risk overrides and a skip audit; expand to full coverage only where the audit shows that selection misses material content or where faithful full text is required. A budget ceiling should be tied to actual remaining pages, not all catalogue pages.

The Elements metadata cohort has 21 Greek-containing parent editions (one Greek-only and 20 mixed), of which 12 are flagged as having open facsimiles. Five have verified complete page counts, totaling 3,174 scan images. It also has 50 Latin-only editions dated 1650 or later. These are catalogue counts, not counts of unprocessed editions or a funding request; several already have correction work. Missing page counts and actual backlog must be reconciled before multiplying to a programme budget.

## Recommended selective workflow

First fix or account for annotation export order (from_alto.go:140); it is not a reason by itself to pay for recognition. Then use four signals together: (1) whether the OCR model has been validated for the actual script on the page; (2) low-confidence regions and missing confidence, rather than only a page mean; (3) layout risk, especially columns, marginalia, calculations and dense geometrical labels; (4) a small random audit of apparently safe pages.

High-risk Greek/mixed-script and multi-column pages should enter the priority queue regardless of a confident Latin-model score. For apparently clean single-column prose, pilot a within-model-and-script low-confidence tail, then add symbol/label/omission triggers. This is a proposed rule, not a validated automatic classifier or a measured saving.

As an operational starting proposal, audit at least 5% of skipped pages at random, stratified across page quarters and scripts, and review corrected mathematical passages against the image. Five percent is a planning choice, not an evidence-derived guarantee. Escalate an edition when the skip audit finds a material miss.

Preserve the OCR, raw first-round output and curated version separately with input/output hashes and provider/page usage records. Save the original confidence before any manual edits. Corrections should be traceable and reversible; do not assign “LLM confidence” from the original OCR score.

Before fixing a production cutoff, use independent reference windows and blinded adjudication to estimate useful-repair recall, harmful changes, mathematical-label accuracy and actual review minutes. Evaluate on held-out editions. The key decision measure is total cost divided by pages that become fit for the intended use, with harmful changes separately reported.

## Method and limits

We compare TEI transcription-body text, keeping printed headings, margin notes, calculations and mathematical labels. We exclude TEI headers, running titles, pagination, signatures, catchwords, curated headings and diagram/object descriptions. Excluding descriptions prevents intentionally supplied English diagram prose from masquerading as hallucinated printed text.

Practical disagreement uses Levenshtein distance divided by the longer normalized string. It joins line-wrap hyphenation, ignores whitespace, punctuation, case, combining accents, long-s distinctions and æ/œ ligature variants. It preserves letters (including Greek), numbers and selected mathematical symbols. Diplomatic disagreement retains case, accents and historical characters while ignoring whitespace and line wrapping. These are sensitivity views, not a replacement for diplomatic transcription standards.

Column reordering can create a very large sequence distance even when many individual words are recognized. The page CSV also includes an order-insensitive character-trigram disagreement measure, which reduces this effect. Neither metric proves accuracy: all can increase after good corrections, harmful rewrites, omissions, changed reading order or version differences.

No character or word error rate against independent ground truth, net improvement rate, provider quality ranking, review-time saving or cost per materially improved page is claimed. Current edition text can include manual work. Annotation text can also prefer transcription files over original OCR. Exact historic input pairing remains unverified even where archived outputs are available.

Language, year, layout, OCR model and scan condition are confounded in this small convenience-selected edition cohort. Four probability pages per edition are insufficient to estimate edition-wide benefit precisely. The examples support error mechanisms and counterexamples; they do not establish a universal Greek/Latin/year effect. Directory-run quality and cost cannot be estimated here: the required comparable directory-run output and paired usage record are unavailable.

All retrievals are read-only. No paid LLM correction was launched. Frozen XML, images, selected-page manifests, archived output provenance and executable measurement scripts are included locally. This is a first empirical pilot, suitable for deciding the next funded scope, not a completed corpus-wide accuracy trial.

## Oxford_1703 — scan 338 — Greek and reading order, despite high confidence

Material workflow improvement; confidence 0.986

Before / image: Greek and Latin lines are interleaved; Greek begins: EPA. κ́γω οη ἐn…

After: Greek reads continuously, beginning: ἡ ΓΔ. λέγω δὴ…; Latin forms a separate continuous argument.

The image has two distinct language columns. The edition restores coherent passages and Greek geometrical labels. This verifies a material workflow improvement in inspected passages, not every word. The alternative Greek OCR is also badly degraded; its whole-page confidence is 0.907 versus 0.986 for Catmus. No archived first-round output recovered for this edition. Column interleaving is also consistent with the ALTO-to-TEI line-order exporter, so this cannot all be credited to LLM correction.

[Hub](https://euclides.huma-num.fr/hub/?datasetId=ds_ej5frn&annotationId=ann_skdyji&currentPageOrKey=338&annotationTab=text) | [Annotation TEI](https://euclides.huma-num.fr/commentaria/api/v1/datasets/ds_ej5frn/annotations/ann_skdyji/tei/338?image_variant=preview) | [Edition TEI](https://euclides.huma-num.fr/commentaria/api/v1/editions/Oxford_1703/tei/338)

## Strasbourg_1566 — scan 14 — Latin columns and Greek quotations

Material workflow improvement; confidence 0.985

Before / image: Left and right column lines alternate inside sentences; e.g. …compro¬ ctangula…

After: Each column is read continuously; Greek quotations and labels are restored.

The scan visibly separates Latin paragraphs into columns. This is a reading-order repair, affecting meaning even where recognized words were good. The 0.985 page score would escape a 0.98 cutoff. No raw LLM intermediate recovered. The local TEI exporter can interleave the original blocks; treating all the ordering improvement as an LLM benefit would overstate its contribution.

[Hub](https://euclides.huma-num.fr/hub/?datasetId=ds_ilx0l7&annotationId=ann_fsoleq&currentPageOrKey=14&annotationTab=text) | [Annotation TEI](https://euclides.huma-num.fr/commentaria/api/v1/datasets/ds_ilx0l7/annotations/ann_fsoleq/tei/14?image_variant=preview) | [Edition TEI](https://euclides.huma-num.fr/commentaria/api/v1/editions/Strasbourg_1566/tei/14)

## Paris_1566 — scan 131 — Recovering the identities of triangles

Material repair present in archived output; confidence 0.963

Before / image: Sint duo triangula AnOCDtI … AE ad AVI DE adDZ …

After: Sint duo triangula A B G & D E Z … A B ad A G vt D E ad D Z …

The scan supports the named triangles and proportional sides. The archived first-round file already contains this repair, so it is not solely a later edition edit. The current OCR snapshot is still an observational baseline, not a reconstructed exact historical input.

[Hub](https://euclides.huma-num.fr/hub/?datasetId=ds_sfmbfc&annotationId=ann_25xpax&currentPageOrKey=131&annotationTab=text) | [Annotation TEI](https://euclides.huma-num.fr/commentaria/api/v1/datasets/ds_sfmbfc/annotations/ann_25xpax/tei/131?image_variant=preview) | [Edition TEI](https://euclides.huma-num.fr/commentaria/api/v1/editions/Paris_1566/tei/131)

## The_Hague_1758 — scan 102 — Symbols change the proposition

Material repair present in archived output; confidence 0.976

Before / image: Le O de Bc eſt & au O de AB√ au O d AC …

After: Le □ de BC eſt = au □ de AB + au □ de AC + au double Rgle CAD.

The image shows square symbols, an equality sign and plus signs; these express the theorem. The repair is present in the archived first-round output. The proposition number visible on the image is XII, not a facsimile page number.

[Hub](https://euclides.huma-num.fr/hub/?datasetId=ds_9m13nh&annotationId=ann_6jfdp6&currentPageOrKey=102&annotationTab=text) | [Annotation TEI](https://euclides.huma-num.fr/commentaria/api/v1/datasets/ds_9m13nh/annotations/ann_6jfdp6/tei/102?image_variant=preview) | [Edition TEI](https://euclides.huma-num.fr/commentaria/api/v1/editions/The_Hague_1758/tei/102)

## London_1570 — scan 867 — A damaged page with recoverable English

Material repair present in archived output; confidence 0.910

Before / image: Ffaplaine smuperficies be ereered perpendioalarly to a plaine saperficies…

After: If a plaine ſuperficies be erected perpendicularly to a plaine ſuperficies…

The visible printed proposition supports the repaired wording. This low-confidence page is a convincing candidate for selective correction. The archived first-round file already has readable wording. This is a deliberately selected challenge page, not a representative prevalence estimate.

[Hub](https://euclides.huma-num.fr/hub/?datasetId=ds_9lpdf8&annotationId=ann_ea4io3&currentPageOrKey=867&annotationTab=text) | [Annotation TEI](https://euclides.huma-num.fr/commentaria/api/v1/datasets/ds_9lpdf8/annotations/ann_ea4io3/tei/867?image_variant=preview) | [Edition TEI](https://euclides.huma-num.fr/commentaria/api/v1/editions/London_1570/tei/867)

## Pesaro_1572 — scan 530 — Mathematical letter labels in Latin

Material repair present in archived output; confidence 0.974

Before / image: In date cubo odtaedrum describere. Slt datus cubus ARCDEFGH…

After: In dato cubo octaedrum deſcribere. Sit datus cubus ABCDEFGH…

The scan supports octaedrum and the cube label ABCDEFGH. More labels in the proof also change; not all have been verified. The example refutes the assumption that only Greek letters or Greek prose need correction.

[Hub](https://euclides.huma-num.fr/hub/?datasetId=ds_g17zx1&annotationId=ann_uomk97&currentPageOrKey=530&annotationTab=text) | [Annotation TEI](https://euclides.huma-num.fr/commentaria/api/v1/datasets/ds_g17zx1/annotations/ann_uomk97/tei/530?image_variant=preview) | [Edition TEI](https://euclides.huma-num.fr/commentaria/api/v1/editions/Pesaro_1572/tei/530)

## Lyon_1603 — scan 16 — OCR loses large portions of a Latin proof

Material repair present in archived output; confidence 0.881

Before / image: Large parts of the opening and end of the proof are gibberish; only fragments remain readable.

After: A continuous lemma and proof, with the triangle, radii and perpendiculars named.

The pale scan and text flowing around a diagram are plausible contributors to the OCR failure. The image supports the recovered central proof wording and structure; this is a passage check, not certification of the complete reconstruction.

[Hub](https://euclides.huma-num.fr/hub/?datasetId=ds_69jfii&annotationId=ann_d0ffde&currentPageOrKey=16&annotationTab=text) | [Annotation TEI](https://euclides.huma-num.fr/commentaria/api/v1/datasets/ds_69jfii/annotations/ann_d0ffde/tei/16?image_variant=preview) | [Edition TEI](https://euclides.huma-num.fr/commentaria/api/v1/editions/Lyon_1603/tei/16)

## Lyon_1603 — scan 64 — A serious LLM error survives in the edition

Verified erroneous LLM reading; confidence 0.996

Before / image: Printed scan: Quadrat. AL. 4. OCR does not supply a reliable complete calculation.

After: Archived first-round output and current edition: Quadrat. AL. ¼

The numeral 4 is clearly printed. The archived output replaces it with one quarter. This is a verified wrong numerical reading in an LLM intermediate; because the OCR calculation was already incomplete, it is not evidence that a correct OCR 4 was worsened. It proves that improved-looking output is not necessarily faithful. The page confidence is 0.996.

[Hub](https://euclides.huma-num.fr/hub/?datasetId=ds_69jfii&annotationId=ann_d0ffde&currentPageOrKey=64&annotationTab=text) | [Annotation TEI](https://euclides.huma-num.fr/commentaria/api/v1/datasets/ds_69jfii/annotations/ann_d0ffde/tei/64?image_variant=preview) | [Edition TEI](https://euclides.huma-num.fr/commentaria/api/v1/editions/Lyon_1603/tei/64)

## Paris_1685 — scan 21 — Already readable French prose

Low incremental benefit in inspected prose; confidence 0.971

Before / image: Outre cela, je me ſers de démonſtrations generales, de ſorte qu’en ayant conceu une…

After: Outre cela, je me ſers de démonſtrations generales, de ſorte qu’en ayant conceu une…

The passage already conveys the argument. The displayed difference is Unicode composition and line joining, with little practical gain in this inspected passage. This is not a claim that the entire edition needs no correction.

[Hub](https://euclides.huma-num.fr/hub/?datasetId=ds_fa95xr&annotationId=ann_i31qou&currentPageOrKey=21&annotationTab=text) | [Annotation TEI](https://euclides.huma-num.fr/commentaria/api/v1/datasets/ds_fa95xr/annotations/ann_i31qou/tei/21?image_variant=preview) | [Edition TEI](https://euclides.huma-num.fr/commentaria/api/v1/editions/Paris_1685/tei/21)

## Paris_1685 — scan 362 — The same edition needs numerical correction

Material workflow improvement; confidence 0.962

Before / image: …comme s à 1… un poligone de oo côtés… comme 22s à 7I…

After: …comme 3 à 1… un poligone de 96 côtés… comme 223 à 71…

The scan visibly prints 3, 96 and 223 à 71. These change mathematical content. No archived raw LLM file recovered, so attribution is to the current correction workflow. A global cutoff of 0.95 would skip this page (confidence 0.962).

[Hub](https://euclides.huma-num.fr/hub/?datasetId=ds_fa95xr&annotationId=ann_i31qou&currentPageOrKey=362&annotationTab=text) | [Annotation TEI](https://euclides.huma-num.fr/commentaria/api/v1/datasets/ds_fa95xr/annotations/ann_i31qou/tei/362?image_variant=preview) | [Edition TEI](https://euclides.huma-num.fr/commentaria/api/v1/editions/Paris_1685/tei/362)

## Antwerp_1654 — scan 19 — High-confidence Latin can still misidentify an object

Material repair present in archived output; confidence 0.992

Before / image: ab aquilatero cons eidem ſphere circumſcripto

After: ab æquilatero cono eidem ſphæræ circumſcripto

The image reads cono, identifying a cone. This is a word-level mathematical object repair, beyond accents or ligatures. It is already in the archived first-round output. The 0.992 confidence would escape even a 0.99 cutoff.

[Hub](https://euclides.huma-num.fr/hub/?datasetId=ds_9ni7al&annotationId=ann_fy0hyh&currentPageOrKey=19&annotationTab=text) | [Annotation TEI](https://euclides.huma-num.fr/commentaria/api/v1/datasets/ds_9ni7al/annotations/ann_fy0hyh/tei/19?image_variant=preview) | [Edition TEI](https://euclides.huma-num.fr/commentaria/api/v1/editions/Antwerp_1654/tei/19)

## Glasgow_1756 — scan 207 — Later Latin still has important letter errors

Material repair present in archived output; confidence 0.984

Before / image: …quod rectus lineis AB, I continetur… ita E ad P.

After: …quod rectis lineis AB, F continetur… ita E ad F.

The image supports F in the rectangle definition and proportion. The repair is in the archived first round. This is a counterexample to a blanket exemption for Latin editions after 1650; it does not establish that every page needs the same treatment.

[Hub](https://euclides.huma-num.fr/hub/?datasetId=ds_ii8nbl&annotationId=ann_ab8glk&currentPageOrKey=207&annotationTab=text) | [Annotation TEI](https://euclides.huma-num.fr/commentaria/api/v1/datasets/ds_ii8nbl/annotations/ann_ab8glk/tei/207?image_variant=preview) | [Edition TEI](https://euclides.huma-num.fr/commentaria/api/v1/editions/Glasgow_1756/tei/207)

## Seville_1576 — scan 215 — Spanish prose with vulnerable geometrical labels

Material repair present in archived output; confidence 0.968

Before / image: …y tirese la linea B O…

After: …y tireſe la linea B D…

The construction and visible line read BD. The archived first round already carries the repair. Spanish prose can remain broadly intelligible while a single geometrical label is wrong.

[Hub](https://euclides.huma-num.fr/hub/?datasetId=ds_uwclpr&annotationId=ann_mz29ot&currentPageOrKey=215&annotationTab=text) | [Annotation TEI](https://euclides.huma-num.fr/commentaria/api/v1/datasets/ds_uwclpr/annotations/ann_mz29ot/tei/215?image_variant=preview) | [Edition TEI](https://euclides.huma-num.fr/commentaria/api/v1/editions/Seville_1576/tei/215)

## Venice_1482 — scan 62 — Early Latin: more than typographical cleanup

Material workflow improvement; confidence 0.980

Before / image: …ouplo plurium laterum…

After: …duplo plurium laterum…

The printed word is duplo. Other local words, abbreviations and references change too. This case supports useful lexical repairs in early Latin, but no recovered raw intermediate isolates their origin. Preservation of historical abbreviations still needs specialist checking.

[Hub](https://euclides.huma-num.fr/hub/?datasetId=ds_6vegrr&annotationId=ann_3pg8ot&currentPageOrKey=62&annotationTab=text) | [Annotation TEI](https://euclides.huma-num.fr/commentaria/api/v1/datasets/ds_6vegrr/annotations/ann_3pg8ot/tei/62?image_variant=preview) | [Edition TEI](https://euclides.huma-num.fr/commentaria/api/v1/editions/Venice_1482/tei/62)

## Oxford_1703 — scan 112 — Fluent Greek can still omit a printed step

Verified current-edition omission; confidence 0.983

Before / image: The scan includes: ἡ δὲ ὑπὸ ΒΚΖ τῇ ὑπὸ ΖΚΓ ἐστὶν ἴση.

After: The current edition skips this equality clause and proceeds to a double-angle statement.

The image explicitly gives the equality of the two angles at K. The edition repairs much surrounding Greek but omits this printed clause. This is a current-workflow omission; a raw LLM intermediate was not recovered, so it cannot be attributed solely to the LLM. Readability and mathematical faithfulness need separate checks.

[Hub](https://euclides.huma-num.fr/hub/?datasetId=ds_ej5frn&annotationId=ann_skdyji&currentPageOrKey=112&annotationTab=text) | [Annotation TEI](https://euclides.huma-num.fr/commentaria/api/v1/datasets/ds_ej5frn/annotations/ann_skdyji/tei/112?image_variant=preview) | [Edition TEI](https://euclides.huma-num.fr/commentaria/api/v1/editions/Oxford_1703/tei/112)