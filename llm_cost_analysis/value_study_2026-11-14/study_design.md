# Is LLM correction worth the cost? Study design

Prepared 2026-11-14. This is a research protocol and one-page feasibility check, **not the results of a corpus-wide evaluation**.

## Decision we want to support

For each type of edition, how much does correction improve usable, faithful text, how often does it introduce serious new errors, and what is the incremental cost per materially improved page? The manager-facing deliverable should recommend a funded scope, supported by representative examples, uncertainty and a cost range.

The working hypothesis is that language/script, publication period, OCR quality, layout and scan quality change the benefit. We will test the hypothesis that Greek/mixed-script editions gain more than later Latin editions; we will not use that hypothesis to label the results in advance.

Two uses need separate decisions: (1) discovery/search and broad text analysis; (2) faithful scholarly quotation, historical spelling and mathematical reading. Text good enough for the former may fail the latter.

## What the first Oxford check establishes

- We successfully retrieved the current annotation and edition TEI for [scan page 360, printed page 335](https://euclides.huma-num.fr/hub/?datasetId=ds_ej5frn&datasetTab=annotations&annotationId=ann_skdyji&currentPageOrKey=360&annotationTab=text), along with the alternative Greek OCR annotation and the scan image.
- There are substantive differences in Greek readability, geometrical letter labels and column reading order. They are not merely TEI markup differences. For example the edition's Latin statement includes `dico angulum ABΓ angulo ΔEZ æqualem eſſe`; the Latin OCR loses/corrupts the angle identifiers in that passage. The scan visibly contains the Greek geometrical labels. This is a candidate demonstration of material restoration, not a full correctness audit.
- The Greek-specific OCR is also heavily corrupted on this page. The study must evaluate it rather than compare Greek only against a Latin OCR model.
- Edition text also contains intentional diagram descriptions in English. These must not be scored as invented prose: they are descriptions of images, not printed running text.
- This convenience example was already known before sampling. It is excluded from any probability-sample estimate. It can appear as a clearly labelled illustrative case.

Open [the self-contained comparison](feasibility/oxford_1703_page_360/comparison.html) for the image and all three texts. Raw XML, retrieval URLs and hashes are preserved beside it.

## Phase 0: establish that the comparison is valid

The UI's Source switch selects two storage sources, not two experimentally assigned conditions. Local code shows:

- Annotation TEI can prefer annotation transcription files or Markdown over the original OCR ALTO. An annotation therefore need not be untouched OCR.
- Edition TEI reads edition-level transcription files. Those can contain raw LLM correction, subsequent manual curation, imported transcriptions or re-alignment work.
- Source selection is stored in local browser state. A hub URL by itself does not guarantee whether the reader sees Annotation or Edition.
- The `fallback_to_origin` query on annotation TEI concerns feature-result fallback; setting it false does not by itself force a raw OCR transcription.

For every candidate edition record the exact dataset, facsimile, annotation/model, edition/volume mapping, image and text hashes, retrieval date, source format, page correspondence and known processing/curation history. Identify (A) untouched OCR; (B) raw LLM output before manual edits; (C) current curated edition text where possible.

**Two valid comparisons:** B versus A estimates the LLM's contribution; C versus A estimates the total correction/curation workflow's contribution. If B is unavailable, report only the latter. Do not market C-A as a pure LLM effect. If a correction used an older scan or merged multiple OCR models, establish the correspondence and disclose the baseline inputs.

Greek/Latin pages must be scored by language-specific region against the appropriate OCR candidate. Keep a second operational comparison to the baseline users actually see. A region-wise combination of the best OCR candidates is a separate baseline, not something silently substituted for the existing pipeline. Frozen baseline selection must not depend on whichever output later looks better.

**Phase-0 gate:** comparisons with fallback contamination, incorrect page alignment, absent baseline or unclear edition/volume mapping do not enter an LLM-only improvement estimate. They may enter a labelled pipeline-value case study.

## Phase 1: a balanced pilot before the full study

Propose 12 editions, six pages each: **72 page pairs**. Four pages per edition come from a reproducible probability sample spread across the book; two are intentionally difficult examples selected using image/layout features before reading either transcription. Keep these samples separate in analysis. The 48 probability-sampled pages estimate typical benefit; the 24 difficult examples explore failure modes. This is a feasibility pilot, not a precise language-wide estimate.

| Group | Pilot editions |
|---|---|
| Greek + Latin | Oxford_1703; Strasbourg_1564; Strasbourg_1566 |
| Latin, 1650 or later | Antwerp_1654; Glasgow_1756 |
| Latin, before 1650 | Venice_1482; Pesaro_1572; Lyon_1603 |
| French | The_Hague_1758; Paris_1685 |
| German / blackletter | Basel_1562 |
| English | London_1570 |

The existing logged corpus offers only two Latin-only post-1650 editions in this pilot. That is not enough for the claim “later Latin needs little correction.” Add independent examples in the expansion phase. Spanish, additional German and directory-mode runs also need expansion; including a single example does not estimate a language effect.

Sampling seed: 20261114. Freeze page eligibility and region choice before scoring. Draw four pages using stratified random sampling over four equal portions of the text-bearing book; record any deterministic exclusions and replacements. Retain blank/title-page frequency separately so a text-page result is not misrepresented as an all-scan result. On mixed pages include both language columns. Difficult-page selection may enrich small type, show-through, dense marginalia, diagrams/labels, tables or spreads, but must not enrich “largest observed improvement.”

At each page inspect the full-page layout and one preselected approximately 150-word passage; bilingual pages can need one passage per language. This is roughly 10,800 reference words before extra bilingual passages. Calibrate effort on the first six page pairs before committing to the expansion size. No new correction-model runs are required to compare existing outputs.

## Measure the essence, not the markup

Maintain three separate layers:

1. **Scholarly content and usability (primary).** Correct words; preserved negation; complete propositions/proofs; correct mathematical letters, numbers and references; retained Greek content; reliable column reading order; preserved marginal/footnote content; and no unsupported additions. A missing paragraph or wrong angle label matters even if most characters are right.
2. **Search and extraction tasks (primary practical outcome).** Recover selected printed passages, identify the right proposition and its number, retrieve predefined names/terms, and follow critical proof references/labels. Define tasks from the image/reference, not from the edition output. Evaluate both original and normalized search modes. Do not substitute an LLM's general impression of readability for accuracy.
3. **Diplomatic fidelity and serialization (secondary).** Report character/word accuracy, diacritics and historical spelling separately from TEI/XML/Markdown structure. This allows minor formatting to be ignored for budgeting without concealing silent modernization or expansion.

Extract transcription content, not TEI headers, XML IDs, geometry coordinates, editorial headings, object descriptions or automatically generated metadata. Align the same page region, language column and passage before comparing. A whole-page linear diff on bilingual, interleaved columns is not an improvement measure.

For the practical text view normalize whitespace, Unicode composition and verified line-wrap hyphenation. Offer a separate search normalization for long-s/ligatures and, where justified, Greek accent-insensitive search. Preserve negation, mathematical labels, numbers and proposition/reference identities; never normalize Greek and Latin lookalikes into one character class. Keep the diplomatic view unchanged. Normalization and column ordering must be documented and applied symmetrically. Parsing follows docs/MARKDOWN_DIALECT.md and docs/TEI_SPEC.md.

Automatic text difference, edit distance, token count and language-model similarity are useful screening tools only. A large change can be a repair or a hallucination; a low change count can conceal a critical missing “not.” Neither the edition nor another LLM is ground truth. Embedding similarity can overlook negation, quantity changes and geometrical identifiers.

## Independent reference and review

Create a reference passage from the scan before showing the reviewer either candidate text. Randomize candidate labels A/B for adjudication and record uncertain readings rather than guessing. The assistant can draft the references and case notes, but a suitably qualified reader should check Greek and mathematically consequential readings. Review at least 20% of ordinary pilot cases independently, plus all uncertain readings and alleged critical regressions. The example Oxford page is unblinded and stays outside the inferential sample.

For each candidate record:

- CER/WER against the independent passage, with both diplomatic and documented practical normalization; not against the LLM edition text.
- Material source errors fixed, correct source readings made wrong, unresolved material errors, and unsupported additions, per 1,000 reference words where applicable.
- Full-page coverage of meaningful text and important zones; paragraph/proposition omissions; wrong column interleaving; critical mathematical/reference errors.
- Pass/fail of the predefined search/extraction tasks and a short evidence-backed explanation.
- Reviewer minutes needed to reach a stated acceptance standard. Measure this only if timed repair is actually performed; do not invent time savings from edit counts.

A correction can be “minor wording cleanup,” “substantial repair,” “essential recovery of unusable content,” “no material change,” “mixed benefit,” “regression,” or “unassessable.” These are rubric judgements supported by examples; numeric thresholds should be calibrated on the first six pages and frozen before the rest are scored. A critical introduced error triggers a separate warning even when average character accuracy improves. “Essential” means the baseline failed a defined research task that the corrected text passes, not merely that it looks nicer.

## Phase 2: explain where the benefit differs

Expand only after the pilot validates source provenance and the rubric. Analyse page-level paired improvements with edition-level uncertainty; do not treat many pages from one edition as independent evidence for a language. Cluster uncertainty at parent edition, keep volumes together, report sample sizes, and separate representative from deliberately difficult pages.

Test script/language, pre/post-1650 (and continuous year), measured baseline OCR error, current scan quality, layout/text density, one/two printed pages per scan, available OCR model, and execution mode. Baseline OCR error may explain benefit better than language alone. Scan quality and typography can be confounded with publication year. Edition-level multilingual labels are not page-level language labels. Use descriptive contrasts first; fit a small predictive model only if the number of independent editions supports it and evaluate on held-out editions.

Provider comparisons require the same baseline and the same page subset at the same acceptance threshold. Existing Fable/OpenAI outputs from disjoint page subsets cannot establish relative quality. Directory mode needs verified outputs, costs and coverage; the prior report's missing cost log means it cannot currently supply a cost-quality estimate.

## Catalogue scale: what we can already count

The selected catalogue has **356 edition records**; **342 have Elements metadata**. Within the latter, **21 contain Greek**, comprising **1 Greek-only and 20 multilingual editions**. **12** have the catalogue's public-domain/NoC-NC facsimile flag; that flag does not mean an aligned, downloadable OCR comparison is available. **50** are Latin-only dated 1650 or later. Counts are parent-edition counts, not duplicated volume rows.

Only **5** of the Greek-containing editions have complete catalogue page counts, totalling **3,174 scan images**: Paris_1536, Strasbourg_1564, Strasbourg_1566, Oxford_1703 and Paris_1814. This is partial coverage, not the page total or required new budget for all 21 Greek-containing editions. Completed work is sunk expenditure and must not be counted again as required future correction without a stated rerun reason. Check actual Greek-content regions rather than pricing every multilingual page as Greek automatically.

## Plans to put in front of the manager

These are **candidate service levels to price after the evaluation**, not conclusions that Greek is essential or Latin unimportant:

| Level | Scope | When justified | Budget calculation |
|---|---|---|---|
| Baseline | Keep OCR; review selected pages; no additional LLM correction | Baseline meets the defined task/accuracy threshold | Zero new LLM spend, plus measured audit/review cost |
| Targeted | Correct failed pages/regions or demonstrably high-benefit edition groups | Pilot confirms a group or page screen identifies material failure | Remaining selected scan images x provider range, plus QA/pilot costs |
| Full | Correct every remaining eligible text page, with QA | Widespread material benefit or high fidelity required throughout | Remaining scan images x provider range, plus QA and any extra passes |

For each plan show both OpenAI and Fable, eligible editions/pages, already-completed exclusions, expected materially improved pages/tasks, regression risk, remaining manual review and low/typical/high USD. Use the existing cost study's broad ranges as provisional rates, then update them with matched pilot costs if new runs are needed. Hard-page targeting can increase per-page cost, so do not assume a 25% page selection costs exactly 25% of a random full run. Do not assume providers have equal accuracy.

Useful decision metrics are incremental USD per materially improved page, incremental USD per newly successful research task, and USD per accepted page (LLM + measured review/repair). A material-error reduction can be reported, but avoid calling an arbitrary severity-weighted error count a monetary saving. A break-even claim needs measured human repair time and an explicitly agreed hourly rate.

## Examples and the final report

Build an evidence card for each selected example: edition/language/year; scan page and printed page; dataset/annotation/model; image crop; exact baseline and corrected excerpt; what materially changed; possible new errors; source/curation provenance; reviewer certainty; and links to the page and exact API representations. Include improvements, unchanged cases and regressions, chosen after the representative sample is scored. Do not cherry-pick only dramatic Greek pages.

Use the same framing/zoom for screenshot pairs and show the Source selector. Hub links need explicit instructions to choose Source=Annotation or Source=Edition because UI source state is local; exact XML API links remain unambiguous. Include original page crops so a manager can check that a correction is supported by the scan. An illustrative large-change card is not a population improvement estimate.

The eventual report should contain: a one-page recommendation; benefit by edition group with uncertainty; practical task results; preservation/new-error audit; source-verifiable example cards; and three funded-scope plans with cost ranges. Keep the detailed methodological appendix and raw paired evidence so the manager summary can later be shortened without losing traceability.

## Next concrete step

Audit provenance and alignment for the 12 pilot editions and build the 72-pair sampling manifest. Start scoring six diverse pairs to calibrate the rubric, then freeze it and score the remainder. If provenance only supports current curated edition versus OCR, explicitly frame the first report as the value of the correction workflow and keep the pure-LLM contribution unanswered until raw intermediate outputs are recovered. No new paid correction run is needed for this first comparison stage.
