# Is Fable a better transcription corrector?

15–16 November 2026

**Fable’s later Venice workflow clearly improves the inspected examples. The available evidence does not establish that Fable is generally a much better corrector than OpenAI, or quantify a provider-wide quality premium.**

## What the evidence supports

Fable’s later Venice workflow clearly improves the inspected examples. The available evidence does not establish that Fable is generally a much better corrector than OpenAI, or quantify a provider-wide quality premium.

The closest available check of untouched outputs contains 14 short prose excerpts from four editions: Fable has zero normalized edits in 845 reference characters across eight excerpts; OpenAI has zero in 569 characters across six excerpts. Both perform well in these selected passages. This is a ceiling in a small, readable-prose sample, not evidence of equal whole-page accuracy.

An extended comparison adds first-import artifacts whose pre-import curation is unknown: 29 excerpts on 26 scan pages across seven editions. Fable has 0 edits / 1,185 characters; OpenAI has 1 / 1,513. The single OpenAI discrepancy is a verb-form difference. That tiny observed difference cannot support “Fable is much better”. Including five deliberately selected control excerpts changes the totals to 3 / 1,470 for Fable and 1 / 1,616 for OpenAI; the extra Fable differences concern a historical numeral shape and abbreviation. The apparent ranking is therefore sensitive to what gets counted.

Consequential failures sit outside these reassuring prose totals. One saved Codex output reads a printed 4 as ¼ in a calculation. Conversely, a Fable round repairs a wrong geometric label. The decision should be based on omitted reasoning, wrong quantities and identifiers, and review effort—not fluent appearance or XML differences.

Funding recommendation: retain OpenAI as an eligible option for individually processed pages; reserve Fable for demonstrably failed workflows and cases where scan review finds a material advantage. Do not promise a universal Fable accuracy gain, or a Greek-specific provider advantage, from this evidence.

## Recovering who produced what

Following the suggested audit, all 28 cost-study datasets were checked through the public Huma-Num annotation API. No examined applied rule identifies Fable, Codex, OpenAI or an LLM correction run. The histories contain OCR, detection, segmentation and layout operations. This is an absence in the public histories inspected on 15 November, not proof that private server logs never recorded the runs.

Git is more informative. Nine historical snapshots preserve 3,116 numbered page artifacts across eight edition keys, including both Venice runs. This is an inventory of saved files, not a count of correct pages, unique facsimile images or chargeable requests. Basel’s original import has 602 numbered files against today’s 599 scan images; the four scored pages were individually aligned to the current images.

Three evidence levels remain separate. Raw: archived round-01 outputs, or Basel’s commit explicitly saying “purely what I got from Fable, no edits yet”. First import: the earliest relevant committed transcription, potentially edited before commit. Current edition: useful for navigation and context, but not counted as untouched model output.

Import/status joins were also inspected for 13 mixed editions, including Oxford, The Hague and Strasbourg 1566. They do not resolve individual-page attribution. Oxford’s import already contains the combined Codex/Fable usage record; The Hague’s import already reports both providers “in parts”. Requests and completion progress do not establish which numbered pages belong to each provider. No page was allocated by writing style, file order or request-count arithmetic.

“Fable” and “GPT-5.6 Sol” are the project’s recorded historical labels. Exact underlying model versions, prompts, image resolutions, retry policies and settings are incompletely preserved. The result concerns these recorded workflows, not every model offered by either vendor.

## The quantitative comparison

The raw comparison uses Basel 1537 and Seville 1576 for Fable, and Lyon 1603 and Paris 1794 for OpenAI. Basel has explicit unedited-output provenance but its execution settings are unknown. Other raw artifacts are saved first rounds; a round-01 response is not necessarily the final response after retries or later rounds.

Latin gives 0 / 418 normalized edits for Fable’s Basel excerpts and 0 / 230 for OpenAI’s Lyon excerpts. French gives 0 / 340 for the Fable-associated Paris 1685 first import and 0 / 339 for the raw OpenAI Paris 1794 excerpts. These are comparisons within language, across different editions and centuries. Spanish supplies Fable-only evidence. Greek supplies OpenAI-associated first-import evidence, with no securely attributed Fable counterpart.

The extended table below excludes deliberately selected confidence controls. It includes seven excerpts on four Paris 1814 volume-one pages because the selected images contain multiple languages. Those excerpts are not independent pages. Neither characters nor excerpts are independent experimental units; no character-level significance test, provider odds ratio or falsely precise confidence interval is reported.

The prose metric deliberately suppresses whitespace, punctuation, case, most diacritics, long-s and common ligature variants. It retains normalized letters, digits and selected mathematical symbols. Thus zero edits means agreement under this content-oriented normalization, not diplomatic transcription perfection. The method can miss accents, spatial calculations, omitted text outside the window and falsely inserted text elsewhere.

## Can language, date or scan quality explain a provider difference?

The observed corpus cannot separate a general provider effect from edition difficulty. Each edition’s attributed cohort has only one provider. Latin dates differ substantially between Basel 1537 and Lyon 1603; the French comparison is Paris 1685 versus 1794. Spanish has no OpenAI counterpart. Greek has no confidently assigned Fable-only cohort. A multivariable regression on these few, nearly error-free windows would create precision rather than identify the answer.

Greek is still a strong reason to budget for correction in the earlier value study. That does not identify the better provider. The present study finds accurate Greek propositions in OpenAI-associated first imports for Strasbourg 1564 and Paris 1814 volume one, but cannot rule out pre-import human edits. These examples justify examining OpenAI output rather than assuming it unusable; they do not prove raw-model parity in Greek.

The earlier scan-quality pilot can help prioritize inspection, but cannot repair this design. An edition-level image-quality score is also entangled with provider, OCR model, typeface, script and era. With only two raw editions per provider, no defensible adjusted “Fable advantage after controlling for scan quality” is estimable.

Other likely influences deserve equal attention: execution mode; prompt and model version; OCR candidates and their block order; page density and mathematical notation; whether the image was supplied at sufficient resolution; retries; and human curation. Confidence belongs to the OCR system and does not measure the LLM’s fidelity. None of these factors is held constant here.

## Venice: an existing same-page comparison, with an important confound

Git preserves Venice 1482’s September OpenAI directory output and its October Fable page-by-page first-round output. The earlier status explicitly records provider codex, model gpt-5.6-sol, execution_mode directory, 284 pages and one request. The later status records 284 Fable requests; its saved round files document the replacement run. No new experiment or paid correction run was launched.

Six small, readable anchors were selected after inspecting differences in the six previously sampled crop regions. Four come from the previous probability page sample; one is a low-confidence challenge and one a high-confidence control. They contain 21 normalized edits in the earlier output and zero in the later output. These are diagnostic anchors selected because they expose repairs—not a representative CER estimate or a “100% better” result.

The important repairs include k.c replacing a wrong R.c on scan 100, restoration of 72 bases on scan 234, and restoration of definition 16 from the garbled “is” on scan 109. The other inspected anchors repair ordinary words or geometric identifiers. This supports replacing this particular failed directory workflow.

Provider and execution mode changed together; so did date, and potentially prompt, model version, OCR candidates and context. The later run may also have had access to an earlier transcription. Therefore Venice estimates a workflow contrast, not a model-only treatment effect. It does not show that page-by-page Fable would beat page-by-page OpenAI on these images.

## What would justify paying more?

The previous cost report’s historical typical planning values were about $0.125 per scan image for OpenAI and $0.381 for Fable. These are cross-edition planning summaries, not a matched quote, current vendor pricing, or the observed cost of the examples here. Used only as an illustration, the $0.255 premium is about $128 for a 500-image edition.

At an assumed reviewer rate of $30/hour, that premium breaks even if Fable saves about 31 seconds of review per image. At $20/hour it is 46 seconds; at $50/hour it is 18 seconds. This calculation assumes equal coverage and counts only machine price versus review time. A consequential mathematical error may have value beyond a simple time saving, but the present study does not estimate that value.

An economical operational choice is to inspect the existing output first, use individually processed OpenAI output where it is adequate, and pay for Fable replacement where examples demonstrate material failures or where a failed bulk workflow must be replaced. A Fable-first option for difficult pages remains a plausible policy, not a validated optimum or a guaranteed saving.

For the next already-funded production jobs, retain provider, exact model, execution mode, prompt revision, image/input hashes and all raw rounds per page. Record substantive review corrections and review time. This adds auditability without requiring a separate paid head-to-head experiment. Natural retries and replacements can then provide better matched evidence.

For management: “We have strong examples that a carefully run correction workflow matters. We have not yet established that Fable deserves its premium on every edition. We can justify targeted Fable use and mathematical review now, while measuring the premium on future production work.”

## Methods, exclusions and limits

Data collection began 15 November 2026; report completed 16 November. Existing outputs were read from Git and Huma-Num public metadata. No correction requests were submitted to Fable, OpenAI or the Huma-Num Ollama service. Source snapshots, URLs, full output inventories and SHA-256 hashes accompany this report.

New image sampling: Basel 1537, Paris 1794, Strasbourg 1564 and Paris 1814 volume one each contribute one seeded page per page-index quarter, with covers/ends restricted by the recorded range. Seed: provider-quality-2026-11-15:<edition>. Readable central prose excerpts were chosen from the images before opening the model output; extra language windows were taken on selected multilingual pages. The full 16-page manifest is retained. Paris 1794 scan 403 is a diagram plate and is excluded from prose scoring, without replacing it.

Reused excerpts: the previous study’s image references for sole-provider Lyon 1603, Seville 1576 and Paris 1685 were rescored against historical artifacts, rather than copied from current-edition scores. Its probability selection and confidence controls remain labeled. Lyon scan 64’s complex calculation and scan 88’s historical notation remain outside prose scoring. The scan-64 severe error is retained as a qualitative case. Difficult Venice abbreviations remain excluded from broad prose CER; the new narrow anchors are explicitly post-hoc diagnostics.

Normalization and matching: NFKD decomposition removes combining marks before case folding, long-s becomes s, ae/oe ligatures expand, and ordinary spacing/punctuation is ignored. Exact semiglobal Levenshtein matching aligns each complete normalized reference to the best substring on the model page; unmatched page prefix/suffix is free. This can select a repeated passage and is optimistic about local placement. It is not a page completeness or hallucination metric. Diagram descriptions, editorial metadata and non-core zones are removed for scoring.

All references and case judgments were produced by this assistant, unblinded, without independent expert validation. Disagreements prompted image rechecks; six reference/representation revisions are recorded. Greek abbreviation expansion and glyph normalization are scoring choices only: source transcriptions were not edited. Edition selection, readable-window exclusions and lack of a second reader can bias results toward easy material.

No causal provider effect, general error-rate ratio, per-edition accuracy guarantee, Greek-specific winner or language/date/scan-quality interaction is established. The useful output is an auditable observational pilot, several substantive historical examples, and a narrower funding claim.

## Extended excerpt results

| Edition | Provider | Evidence | Excerpts | Characters | Edits |

|---|---|---|---:|---:|---:|

| Basel_1537 | Fable | raw | 4 | 418 | 0 |

| Lyon_1603 | OpenAI | raw | 3 | 230 | 0 |

| Paris_1685 | Fable | first import | 4 | 340 | 0 |

| Paris_1794 | OpenAI | raw | 3 | 339 | 0 |

| Paris_1814_vol1 | OpenAI | first import | 7 | 608 | 0 |

| Seville_1576 | Fable | raw | 4 | 427 | 0 |

| Strasbourg_1564 | OpenAI | first import | 4 | 336 | 1 |

## A consequential wrong number in raw OpenAI output

Printed 4 becomes ¼.

The scan prints “Quadrat. AL. 4”; Codex round-01 already says “¼”. This is a wrong model reading, not proof it worsened a correct OCR numeral: the OCR calculation was incomplete. This probability-sampled page was excluded from prose CER because the full notation could not be scored reliably. The severe error still belongs in the decision.

[Huma-Num scan 64](https://euclides.huma-num.fr/hub/?datasetId=ds_69jfii&currentPageOrKey=64&annotationTab=text)

![Scan detail](review/case_Lyon_1603_64_detail.png)

## Fable repairs a geometric point label

OCR BO becomes BD in the raw Fable round.

The scan and construction support BD. This repair is present in the saved first-round artifact, before later curation. It demonstrates material usefulness in Spanish; it is not a comparison with OpenAI on the same page.

[Huma-Num scan 215](https://euclides.huma-num.fr/hub/?datasetId=ds_uwclpr&currentPageOrKey=215&annotationTab=text)

![Scan detail](review/case_Seville_1576_215_detail.png)

## Fable-associated output preserves important numbers

The first import has 3:1, 96 sides and 223:71.

These numbers match the scan and repair the current OCR reading. Git moves this evidence earlier than the current curated edition, but the first-import text is not a proven untouched Fable response. Do not attribute an exact error reduction solely to the model.

[Huma-Num scan 362](https://euclides.huma-num.fr/hub/?datasetId=ds_fa95xr&currentPageOrKey=362&annotationTab=text)

![Scan detail](review/case_Paris_1685_362_detail.png)

## OpenAI preserves a French theorem

AG, AL, ABCD, AE and AI agree with the scan.

The original Codex round reproduces the central theorem about two rectangular parallelepipeds. The 88-character normalized reference has zero edits. This is a positive OpenAI example selected from a seeded page sample.

[Huma-Num scan 208](https://euclides.huma-num.fr/hub/?datasetId=ds_fcnxho&currentPageOrKey=208&annotationTab=text)

![Scan detail](review/case_Paris_1794_208_detail.png)

## An OpenAI-associated Greek statement reads correctly

The vertically opposite angles proposition matches the scan.

All 69 normalized reference characters agree. This is an initial-import artifact associated with the documented Codex run, not a saved raw round: any curation before import is unknown. It counters a blanket claim that OpenAI-associated Greek output is unusable.

[Huma-Num scan 65](https://euclides.huma-num.fr/hub/?datasetId=ds_ypncw4&currentPageOrKey=65&annotationTab=text)

![Scan detail](review/case_Strasbourg_1564_65_detail.png)

## Explicitly unedited Fable output is strong in Latin

The central parallelogram statement matches the scan.

The import commit explicitly says “purely what I got from Fable, no edits yet”. The checked statement has zero normalized edits in 116 characters. Raw and current scan page alignment was independently checked here; original full-run settings remain unknown.

[Huma-Num scan 171](https://euclides.huma-num.fr/hub/?datasetId=ds_yp3x8a&currentPageOrKey=171&annotationTab=text)

![Scan detail](review/case_Basel_1537_171_detail.png)

## Venice: a repaired point label

Earlier R.c → later k.c; the scan supports k.c.

Both saved outputs refer to the same scan. The later run repairs a mathematical identifier and restores Proposition 24 from “2a”. Provider, execution mode, date and possibly prompt/model version all changed, so this is a workflow comparison.

[Huma-Num scan 100](https://euclides.huma-num.fr/hub/?datasetId=ds_6vegrr&currentPageOrKey=100&annotationTab=text)

![Scan detail](review/case_Venice_1482_100.png)

## Venice: restored number of bases

Earlier missing number → later 72 bases.

The scan visibly prints “corpus.72.basium”. The early output loses 72; the later Fable round restores it. This is substantive evidence for rerunning this failed directory workflow.

[Huma-Num scan 234](https://euclides.huma-num.fr/hub/?datasetId=ds_6vegrr&currentPageOrKey=234&annotationTab=text)

![Scan detail](review/case_Venice_1482_234.png)

## Venice: restored proof reference

Earlier “is” → later definition 16.

The scan prints “16.diffinitionẽ”. The earlier output has “per.is.oiffinitioné”; the later Fable output restores “16”. A garbled reference makes the proof harder to follow.

[Huma-Num scan 109](https://euclides.huma-num.fr/hub/?datasetId=ds_6vegrr&currentPageOrKey=109&annotationTab=text)

![Scan detail](review/case_Venice_1482_109.png)