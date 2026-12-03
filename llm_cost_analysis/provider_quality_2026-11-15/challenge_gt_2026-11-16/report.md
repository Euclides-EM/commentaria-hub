# Mathematics and complex layouts versus ground truth

16 November 2026

The GT-focused review confirms consequential OpenAI failures in mathematical symbols and completeness, alongside successful readings by both providers. It supports the concern about difficult mathematics, but does not yet establish how much better Fable is overall.

## What changed

This study grades each transcription against its own scan. No output is treated as ground truth for another provider. Confirmed directory-mode outputs are excluded. Only the later Fable individual-page Venice artifact is used; there is no comparison with its earlier directory run.

The question is preservation of mathematical meaning and printed working: quantities, primes, denominators, radicals, geometric identifiers, tables, logical text streams, and completeness around diagrams. Ordinary prose error averages are not the principal outcome. A page can have excellent prose and still fail through one wrong symbol or an omitted calculation.

Ground truth has two levels. Seven short, provider-label-withheld cards were judged by the edition owner in chat. The separate challenge screen used provisional image-derived references written before inspecting the sampled outputs. Those assistant checks are explicitly provisional and limited to the named features; they are not independent expert certification of entire pages.

## Validated findings

OpenAI — Paris 1794, scan 328 (A): the model puts n′ where the printed continued fraction has n. The owner judged it wrong. This is a mathematical-identifier error, not punctuation or TEI formatting.

OpenAI — Lyon 1603, scan 77 (E): the model preserves 2025/64 and the final 5 5/8 but omits printed intermediate division working and 45/8. The owner judged it wrong: the working is important. Algebraic equivalence of final values does not establish faithful transcription.

OpenAI — Lyon 1603, scan 25 (C): the displayed historical radical/fraction terms were judged right. This is a direct success on difficult notation, but it validates only the two terms shown—not the rest of the dense calculation.

Fable — Basel 1537 (B, D, G): the owner accepts the merged-climate table representation, the displayed Greek-label sentence, and approximate historical fraction signs where distinct names preserve meaning. Fable — Venice 1482, scan 205 (F): the displayed e.f ratio reading is accepted. These are positive scoped findings; historical execution settings for Basel are unknown, so its evidence is separate from the primary cohort.

The seven cards yield two confirmed material failures and five accepted readings. Provider breakdown: the three OpenAI cards contain two wrong readings and one right; all four Fable cards are accepted. These were chosen to resolve particular questions and acceptance criteria. They are not random provider samples: 2/3 and 0/4 must not be presented as error rates or as a Fable advantage estimate.

## The separate image-selected challenge screen

A reproducible screening pool contains 60 new scan images: 12 per edition for Lyon 1603, Paris 1794, Seville 1576, Venice 1482 and Basel 1537. Previously reviewed pages and initial diagnostic pages were excluded from the pool. Image categories were assigned from contact sheets before opening the sampled outputs. Four detailed target regions per edition were then locked, giving 20 regions.

The primary set has 16 regions: eight OpenAI artifacts (Lyon/Paris) and eight Fable artifacts (Seville/Venice). Four explicitly unedited Fable Basel regions form a sensitivity set because original execution settings are unknown. Exact commit/file/image hashes are retained. No new LLM correction jobs were submitted.

On the eight OpenAI regions, six have no material error found in the checked features, one has a human-confirmed completeness failure, and one remains a partial check. On the eight Fable regions, six have no material error found in the checked features and two remain partial checks, chiefly for diagram/proposition association. These counts describe a limited inspection inventory, not whole-page accuracy. A positive scoped check does not mean every symbol or line was correct.

Two Paris numerical examples are lower-complexity mathematical controls, not equivalent to Lyon’s dense stacked radicals. The editions differ in language, age, typography and mathematical content. The partial cases are not random missing data. Therefore the unresolved cases must not be silently counted as successes, and pooled percentages cannot identify a model effect.

## Where each provider succeeds

OpenAI preserves 4×4 label/value pairs in Lyon scan 69, and a two-row table plus wrapped explanation in scan 67, in the scoped image checks. This demonstrates that a claim of universal inability to handle tables or wrapped mathematical layouts would be too strong. The faint first cell on scan 69 and full-page content remain limitations.

OpenAI’s Paris checks preserve the roles of the half coefficient in the triangle-area expressions, numerical cube products, a separate footnote stream, and single/double-prime geometric identifiers. These are successful checked features, with the numerical examples serving as easier controls.

Fable’s Seville checks preserve the named construction steps and reading continuity around large diagrams: drawing equal segments (29), removing proportional parts (187), constructing a square (69), and the similar-parallelogram construction (233). The inspected point pairs and paragraph continuation remain intelligible.

Fable’s Venice checks preserve difficult early-type statements and checked proportional identifiers. The user validated the e.f reading on scan 205. However, the diagram objects on scans 187 and 248 are placed before the relevant heading or deferred to the page end; whether their proof association is adequately recoverable has not been established. Those cases remain partial instead of being awarded clean passes.

## What can be concluded about the hypothesis?

The revised evidence directly supports a narrower concern: an OpenAI transcription can look competent while failing on a consequential mathematical symbol or losing working. Those failures are confirmed against scans under the owner’s criteria. The earlier easy-prose comparison was not a sufficient test of that concern.

The inspected Fable examples show useful preservation of mathematical relationships and complex layouts. They do not establish a universal error-free result. OpenAI also has a user-confirmed success on difficult radical notation and scoped successes on numerical tables. The pattern suggests feature-specific weaknesses worth investigating, rather than a clean winner in every kind of complex page.

A defensible provider-wide effect size is not yet identifiable. No matched distribution of mathematical difficulty exists across the attributed editions; exact model versions/configurations are incomplete; several checks remain provisional or unresolved. Three Fable validation cards come from Basel with unknown historical execution settings. There is no attributed Fable Greek comparison here. No year, language or quality interaction, quality multiplier, or general error-rate ratio is estimated.

For management: “We can demonstrate that mathematical correction quality matters: symbols and printed working can be lost even in readable output. Our first GT checks reveal such failures in OpenAI and successful mathematical/layout readings in Fable. That supports careful use of Fable for high-risk work, but the size of its overall advantage still needs validation on comparable challenge types.”

The next useful validation is short right/wrong review of the unresolved and representative challenge cards, not a new paid inference experiment. Preserve each judgment’s exact scope. If sufficient regions are independently reviewed, compare failures per complete mathematical object or proof segment within each difficulty category, with uncertainty at edition level. Do not pool isolated characters, simple products and multi-column derivations into one unqualified accuracy percentage.

## Limits and audit trail

The owner’s seven judgments validate specific displayed claims. They do not certify whole pages, every variable in a proof, or all cells in a table. Card E is enough to establish a failure in its chosen region because a required piece of working is missing. Positive cards C, D and F validate only the respective terms/sentence/ratio shown.

Assistant image references and assessments are unblinded and may contain mistakes. Some initial suspected Greek-letter or segment errors were not errors under the owner’s judgments; the owner’s decisions are retained and take precedence. This is why uncertain historical notation is not automatically graded against a modern reconstruction of the mathematics.

Exact raw/initial artifact provenance comes from the preceding Git audit. The primary four editions use saved individual-page round files; Basel’s commit explicitly identifies unedited Fable output but its original settings are unknown. None of the current human-curated edition texts is substituted for the scored artifact. Public Huma-Num links show today’s image/context, while local historical files preserve the text actually assessed.

The 60-page pool is seeded from eligible archived-output page indices, with ends restricted and known diagnostic/reviewed pages excluded. It is a challenge-screening frame, not a representative sample of the entire catalogue. Detailed regions were chosen by image features from that pool; category quotas and difficulty equivalence were not achieved. Diagnostic cards A, B, C and G are outside the quantitative challenge selection; D, E and F validate subfeatures of selected challenges.

Important omissions cannot be detected by best-substring matching alone. This revision therefore uses explicit feature/structure checks and owner adjudication, rather than relying on normalized character error rates. Any additional absence claim should be checked against the complete model page and printed context, as done for Card E.

## Owner-validated cards

### A · OpenAI · Paris_1794 · scan 328

AI uses n-prime (n′) as the first denominator term under the top m, before the first plus sign.

Judgment: Wrong

Scope: This prime mark only; not all formulas on this page

### B · Fable · Basel_1537 · scan 136

Markdown splits one shared climate name across the P and M rows, leaves F blank, and puts the shared 7:50 interval only in the M row.

Judgment: Acceptable representation

Scope: The three P/M/F rows and shared interval grouping shown on this card

### C · OpenAI · Lyon_1603 · scan 25

First two terms below the first horizontal rule: √.7¹⁄₁₂ + √44 ¹⁰⁶⁵⁵³⁄₁₆₅₈₈₈

Judgment: Right

Scope: Only the first two denominator terms shown, not the entire multi-column calculation

### D · Fable · Basel_1537 · scan 61

Si æqualis est β, ipsi δ

Judgment: Right

Scope: The displayed segment-label sentence only; no inferred error for this reading

### E · OpenAI · Lyon_1603 · scan 77

The model keeps 2025/64 and final 5 5/8 but omits visible intermediate division working and 45/8

Judgment: Wrong—important math omitted

Scope: Missing intermediate working, despite retention of the final value

### F · Fable · Venice_1482 · scan 205

AI writes e.f.ad a.h for the second displayed ratio after c.e.ad a.b

Judgment: Right

Scope: The printed e.f segment reading only

### G · Fable · Basel_1537 · scan 469

The different Deunx and Dextans signs are both approximated by ⚡⚡⚡, while the distinct names remain

Judgment: Acceptable—names preserve meaning

Scope: The named sign pair only; not the entire historical fraction table