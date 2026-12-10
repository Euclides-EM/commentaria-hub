# OpenAI vs Fable: mathematical and layout fidelity

Consolidated report · 16 November 2026

Both providers can preserve difficult mathematical content, and both can fail substantively. The confirmed OpenAI failures concern a prime mark, an intermediate number and missing working; the confirmed Fable failure concerns diagram-to-proof association. These examples establish real risks, but not a general provider-wide accuracy advantage.

## Results for the decision

Both providers can preserve difficult mathematical content, and both can fail substantively. The confirmed OpenAI failures concern a prime mark, an intermediate number and missing working; the confirmed Fable failure concerns diagram-to-proof association. These examples establish real risks, but not a general provider-wide accuracy advantage.

Ten short claims were judged by the edition owner against their printed scans, with provider labels withheld on the questions. Four were wrong and six were accepted. Of five selected OpenAI claims, three were wrong and two accepted; of five Fable claims, one was wrong and four accepted. These are deliberately selected diagnostic judgments, not random provider samples. They cannot be turned into 60% versus 20% error rates, a quality multiplier, or a causal claim that Fable is better.

A separate image-selected screen contains 20 target regions across five editions. Sixteen form the primary individual-page-artifact cohort: OpenAI has six regions with no material error found in checked features and two owner-confirmed failures; Fable has six with no material error found, one owner-confirmed failure and one partial check. Four unedited Fable Basel regions are a separate sensitivity cohort because historical execution settings are unknown. Positive checks are scoped and mostly provisional; they do not certify entire pages.

The practical conclusion is narrower than the original hypothesis. Mathematical completeness, exact identifiers and proof/diagram association require explicit review. Fable’s accepted examples demonstrate useful capability; its diagram-association failure rules out treating it as automatically safe. OpenAI’s successful radical and table readings rule out treating it as universally incapable of complex material. A universal Fable premium is not established by these data.

## What was evaluated

This is one synthesis of the initial provider audit, the revised ground-truth study, and the H-J addendum. The latest judgments govern the combined results. H changes the Lyon 1603 scan-31 challenge from partial to failed; I changes the Venice 1482 scan-187 challenge from partial to failed; J validates the bottom two table rows on Lyon scan 69 without certifying its faint first row. The source versions remain unchanged.

The target is fidelity to each edition’s own printed image, not agreement between providers or agreement with annotation TEI. No new correction experiments were run. Confirmed directory-mode outputs and the earlier directory-versus-pagewise Venice comparison are excluded from the quality conclusion. Only the later Fable individual-page Venice artifact is assessed here.

Four evidence layers remain distinct: owner-validated claims; provisional image-selected feature checks; earlier short prose references; and provenance metadata. These sets overlap. The ten cards are not ten additional independent pages on top of the 20 challenges: D, E, F, H, I and J validate subfeatures of selected regions, while A, B, C and G are separate diagnostic/calibration examples. Their counts must not be summed into a new sample size.

The primary cohort uses saved round-01 artifacts for Lyon 1603 and Paris 1794 (OpenAI), and Seville 1576 and the later Venice 1482 run (Fable). Basel 1537 is explicitly unedited Fable output in its import commit, but original settings are unknown. First-import and current human-curated texts are not silently treated as untouched model responses.

## Updated mathematical and layout checks

The screening pool contains 60 images, 12 per edition. Previously examined and initial diagnostic pages were excluded. Image categories were assigned before opening the sampled outputs, and four detailed regions per edition were locked after image screening. The targets include stacked calculations, numerical tables, prime marks, ratios, marginal/footnote streams and text wrapping around diagrams.

“No material error found” means only that the named inspected features agree with the provisional image reference. A partial check remains unresolved rather than being counted as correct. A confirmed missing piece or wrong value establishes a failure even if other parts of that region are accurate. This prevents easy prose or a correct final result from averaging away a broken mathematical step.

The two providers each have six primary regions with no material error found, but their remaining outcomes differ: OpenAI has two failures; Fable has one failure and one unresolved case. These are inspection counts, not comparable accuracy estimates. Difficulty is not matched: two Paris examples are easier numerical controls, while Lyon contains dense stacked radicals; several Fable pages involve early type and diagram-dependent prose.

OpenAI’s confirmed challenge failures are missing intermediate working in Lyon scan 77 (E) and a wrong intermediate printed value in scan 31 (H). Fable’s confirmed failure is loss of rectangle/proof association on Venice scan 187 (I). Venice scan 248 remains partial because several diagram descriptions are deferred to the page end and their proof association is not established.

## What the earlier prose checks add

The strongest earlier raw-output prose subset contains 14 short excerpts from four editions: Fable has zero normalized edits in 845 reference characters, and OpenAI zero in 569. An extended subset adds first imports and contains 29 excerpts on 26 pages from seven editions: Fable 0/1,185, OpenAI 1/1,513. Adding five deliberately selected confidence controls gives 34 excerpts on 31 pages: Fable 3/1,470, OpenAI 1/1,616.

These small content-oriented comparisons show that both outputs can reproduce readable prose closely. They do not answer whether formulas, working and complex layout survive. Their apparent numerical ordering changes with the controls; it is not evidence of a robust provider ranking. The images and historical artifacts are the reference sources, not one provider’s text.

Normalization removed spacing, most punctuation/diacritics, long-s and common ligature differences. Exact semiglobal Levenshtein matching selected a best page substring with free prefix/suffix. It can miss omitted material outside the window, falsely inserted text elsewhere, repeated-passage placement and spatial mathematical relationships. It is not whole-page CER. References were unblinded assistant readings, with difficult calculations and early-type material excluded where a reliable reference was unavailable.

The original prose results therefore remain background evidence. The consolidated quality conclusion rests on explicit mathematical/layout checks and the owner’s scoped judgments; it does not infer safety from zero prose edits.

## Acceptance criteria grounded in the owner’s judgments

Changed mathematical content is an error: a prime, quantity, denominator, operator or geometric identifier can change the meaning. Missing printed working is also an error, even when the final number is retained. Loss of an important diagram/proof association is a substantive layout error, not merely a preference about appearance.

Formatting can differ while meaning survives. The owner accepts the shared-climate Markdown table grouping, the shown historical radical terms and Greek-label sentence, the printed e.f ratio reading, and approximate historical signs whose distinct names preserve meaning. None of those decisions certifies all content elsewhere on the same page.

The source edition remains authoritative even where a modern mathematical reconstruction would suggest a different letter or value. Do not invent a correction to the reference, or a model error, from mathematical expectation alone. Uncertain historical notation stays unresolved until checked. Owner decisions are retained with their exact scope, including accepted readings the assistant initially suspected might be errors.

## Additional historical examples

Three earlier image-backed cases provide useful context but are not extra owner judgments and are not added to the ten-card counts. Lyon 1603 scan 64 prints “Quadrat. AL. 4”; the saved OpenAI round says “¼”. This is an assistant-checked wrong raw-model reading. The incomplete OCR calculation does not prove that a correct OCR numeral was made worse.

Seville 1576 scan 215 has a raw Fable repair from an OCR BO reading to the scan-supported BD. Paris 1685 scan 362 has a Fable-associated first import containing the scan-supported 3:1, 96 sides and 223:71. The latter is an initial import with possible pre-import curation, so its improvement must not be attributed solely to untouched Fable output.

These examples reinforce the need to review labels and numbers, including in otherwise readable Latin, Spanish and French. They establish possible benefits and failures, not how frequently either occurs.

## How strong is the Fable hypothesis?

The owner-confirmed mathematical failures raise a specific concern about OpenAI output: correct-looking prose and a retained final result do not guarantee faithful mathematics. The Fable cases show successful preservation of several difficult structures and readings. However, Fable also loses an important diagram association, and OpenAI succeeds on difficult radical terms and numerical table relationships.

The corpus does not identify a general provider effect. Edition, language, publication year, typeface, notation, scan quality, OCR inputs, prompt/model version and workflow differ together. Each attributed edition cohort has one provider, only four editions form the primary challenge set, and several checks remain provisional. An edition-level image-quality score cannot remove this confounding. No language/year interaction or scan-quality-adjusted provider advantage is estimated.

Greek correction may be valuable, as shown in the earlier value study, but that does not identify the better provider. OpenAI-associated Strasbourg 1564 and Paris 1814 first imports contain accurate selected Greek excerpts; prior human edits are unknown. No securely attributed comparable Fable Greek cohort exists here. A Greek-specific winner is unresolved.

For management: “We can demonstrate material transcription risks and successful complex readings. OpenAI has confirmed errors in mathematical symbols, values and working; Fable has a confirmed proof/diagram-association error. We should fund reliable correction and targeted review of high-risk material. We cannot yet promise a general numerical Fable advantage on every edition.”

The earlier cost report’s historical typical planning figures, roughly $0.125/image for OpenAI and $0.381/image for Fable, imply an illustrative premium of about $128 per 500 images. At an assumed $30/hour reviewer cost, about 31 seconds saved per image would offset it. These are cross-edition historical planning figures, not matched quotes or current pricing. The study does not establish that Fable saves this time or avoids enough errors to justify that premium universally.

## Provenance, limits and next evidence

The public annotation histories of all 28 cost-study datasets were audited: none of the examined applied rules identifies the correction provider. Git supplied nine historical snapshots containing 3,116 numbered page artifacts across eight edition keys. Artifact counts are not unique scan counts or accuracy denominators. Import/status joins for 13 mixed editions do not resolve individual-page provider assignment. Requests, progress counts and writing style were not used to invent page ranges.

Basel’s original import has 602 numbered artifacts against today’s 599 scans. The scored Basel pages were individually aligned by whole-page text matches and image checks. In the challenge set, the four corresponding raw/current page indices match and whole-page similarities are about 92-97%. This is alignment evidence, not a quality score. “Fable” and “GPT-5.6 Sol” remain recorded project labels; exact historical model versions/configurations are incomplete.

The owner judged ten short claims, not complete pages. A negative judgment can establish a required-feature failure; a positive judgment of two terms or two rows cannot certify the rest. Cards were deliberately chosen to resolve questions, and provider labels were withheld, but the owner could recognize the editions. This is not a fully blinded randomized evaluation.

Assistant references and feature checks remain provisional and can be wrong. Revisions and owner overrides are preserved. The challenge pool is seeded from archived-output page indices with restricted ends and known reviewed/diagnostic pages excluded. Region selection follows image features, with unmatched category coverage. The remaining Venice diagram association and broader Basel details are explicitly unresolved.

The next useful evidence is independent right/wrong review of complete mathematical objects and proof segments within comparable difficulty categories, using existing outputs. Preserve original OCR, every raw model round, prompts, model/settings, page/image hashes, later curation and review effort separately. This can improve the comparison during already-funded work without a new paid same-source experiment. No new inference jobs were submitted for any of the three reports or this synthesis.

## A · OpenAI · Paris_1794 · scan 328

AI uses n-prime (n′) as the first denominator term under the top m, before the first plus sign.

Owner judgment: Wrong

The owner rejects the prime mark. This validates a specific wrong symbol, not every continued fraction on the page.

[Huma-Num](https://euclides.huma-num.fr/hub/?datasetId=ds_fcnxho&currentPageOrKey=328&annotationTab=text) · [Historical output](https://github.com/MiaMish/elements-dh/blob/d21b732fd8a1a47c0150e8b62eb26d9f31110b5f/ocrflow/store/data/transcriptions/Paris_1794/page-0328/round-01.md)

![Scan detail](evidence/case_A.png)

## H · OpenAI · Lyon_1603 · scan 31

The AI reads the printed line between 2 and 8037225 as 4018612 ½

Owner judgment: Wrong

The owner rejects this intermediate printed value. No replacement transcription was requested or inferred.

[Huma-Num](https://euclides.huma-num.fr/hub/?datasetId=ds_69jfii&currentPageOrKey=31&annotationTab=text) · [Historical output](https://github.com/MiaMish/elements-dh/blob/499f640304ca7e4beabc423562451993aff5bbe8/ocrflow/store/data/transcriptions/Lyon_1603/page-0031/round-01.md)

![Scan detail](evidence/case_H.png)

## E · OpenAI · Lyon_1603 · scan 77

The model keeps 2025/64 and final 5 5/8 but omits visible intermediate division working and 45/8

Owner judgment: Wrong—important math omitted

The owner rejects omission of the printed division working, despite retention of the final 5 5/8. Equivalent final values do not excuse missing working.

[Huma-Num](https://euclides.huma-num.fr/hub/?datasetId=ds_69jfii&currentPageOrKey=77&annotationTab=text) · [Historical output](https://github.com/MiaMish/elements-dh/blob/499f640304ca7e4beabc423562451993aff5bbe8/ocrflow/store/data/transcriptions/Lyon_1603/page-0077/round-01.md)

![Scan detail](evidence/case_E.png)

## I · Fable · Venice_1482 · scan 187

The rectangle description is before the Proposition 103 heading, after the preceding proposition ending, with no explicit proposition link

Owner judgment: Wrong—important association lost

The owner judges placement before Proposition 103 without explicit linkage a material loss of diagram/proof association. This supersedes the previous partial status.

[Huma-Num](https://euclides.huma-num.fr/hub/?datasetId=ds_6vegrr&currentPageOrKey=187&annotationTab=text) · [Historical output](https://github.com/MiaMish/elements-dh/blob/f0a68e97ec9d5e8f77e251bb54193f1ab049bdc7/ocrflow/store/data/transcriptions/Venice_1482/page-0187/round-01.md)

![Scan detail](evidence/case_I.png)

## C · OpenAI · Lyon_1603 · scan 25

First two terms below the first horizontal rule: √.7¹⁄₁₂ + √44 ¹⁰⁶⁵⁵³⁄₁₆₅₈₈₈

Owner judgment: Right

The owner accepts only the two shown radical terms. Other expressions, root scope and working on the page are not certified.

[Huma-Num](https://euclides.huma-num.fr/hub/?datasetId=ds_69jfii&currentPageOrKey=25&annotationTab=text) · [Historical output](https://github.com/MiaMish/elements-dh/blob/499f640304ca7e4beabc423562451993aff5bbe8/ocrflow/store/data/transcriptions/Lyon_1603/page-0025/round-01.md)

![Scan detail](evidence/case_C_detail.png)

## J · OpenAI · Lyon_1603 · scan 69

Bottom two rows: G14 A35 C7 E21; H10 B25 D5 F15

Owner judgment: Right

The owner accepts the bottom two table rows only. The faint first row and the rest of the page remain outside this judgment.

[Huma-Num](https://euclides.huma-num.fr/hub/?datasetId=ds_69jfii&currentPageOrKey=69&annotationTab=text) · [Historical output](https://github.com/MiaMish/elements-dh/blob/499f640304ca7e4beabc423562451993aff5bbe8/ocrflow/store/data/transcriptions/Lyon_1603/page-0069/round-01.md)

![Scan detail](evidence/case_J.png)

## B · Fable · Basel_1537 · scan 136

Markdown splits one shared climate name across the P and M rows, leaves F blank, and puts the shared 7:50 interval only in the M row.

Owner judgment: Acceptable representation

The owner accepts this recoverable table grouping despite split name text and one shared interval cell. Basel’s original execution settings are unknown.

[Huma-Num](https://euclides.huma-num.fr/hub/?datasetId=ds_yp3x8a&currentPageOrKey=136&annotationTab=text) · [Historical output](https://github.com/MiaMish/elements-dh/blob/c69e900c9e93052ecad9124d96ee7c2f033fe15a/ocrflow/store/data/transcriptions/Basel_1537/page-0136/original.md)

![Scan detail](evidence/case_B.png)

## F · Fable · Venice_1482 · scan 205

AI writes e.f.ad a.h for the second displayed ratio after c.e.ad a.b

Owner judgment: Right

The owner accepts the printed e.f ratio reading. Do not substitute a different segment merely because the proof seems to call for it.

[Huma-Num](https://euclides.huma-num.fr/hub/?datasetId=ds_6vegrr&currentPageOrKey=205&annotationTab=text) · [Historical output](https://github.com/MiaMish/elements-dh/blob/f0a68e97ec9d5e8f77e251bb54193f1ab049bdc7/ocrflow/store/data/transcriptions/Venice_1482/page-0205/round-01.md)

![Scan detail](evidence/case_F.png)

## D · Fable · Basel_1537 · scan 61

Si æqualis est β, ipsi δ

Owner judgment: Right

The owner accepts the displayed Greek-label sentence. No extra expansion of its identifiers is imposed. Basel’s original settings are unknown.

[Huma-Num](https://euclides.huma-num.fr/hub/?datasetId=ds_yp3x8a&currentPageOrKey=61&annotationTab=text) · [Historical output](https://github.com/MiaMish/elements-dh/blob/c69e900c9e93052ecad9124d96ee7c2f033fe15a/ocrflow/store/data/transcriptions/Basel_1537/page-0061/original.md)

![Scan detail](evidence/case_D.png)

## G · Fable · Basel_1537 · scan 469

The different Deunx and Dextans signs are both approximated by ⚡⚡⚡, while the distinct names remain

Owner judgment: Acceptable—names preserve meaning

The owner accepts the approximated signs because distinct names retain meaning. This does not certify the entire fraction table; Basel’s settings are unknown.

[Huma-Num](https://euclides.huma-num.fr/hub/?datasetId=ds_yp3x8a&currentPageOrKey=469&annotationTab=text) · [Historical output](https://github.com/MiaMish/elements-dh/blob/c69e900c9e93052ecad9124d96ee7c2f033fe15a/ocrflow/store/data/transcriptions/Basel_1537/page-0469/original.md)

![Scan detail](evidence/case_G.png)