# Export order confounds the apparent LLM benefit

The local implementation of `BuildTEIFromALTO` in `ocrflow/pkg/tei/from_alto.go`:

1. Flattens all lines across ALTO blocks (lines 115–137).
2. Sorts them globally by y, then x (lines 140–150).
3. Emits consecutive runs as TEI `ab` blocks (lines 153–187).

Two side-by-side columns therefore alternate lines whenever their vertical positions alternate. The live Strasbourg 1566 scan 29 annotation TEI shows this pattern: the initial source line IDs alternate between original blocks, e.g. `line_page_29_2_1`, `line_page_29_4_1`, `line_page_29_2_2`, `line_page_29_5_1`, `line_page_29_2_3`. Original block identity remains encoded in each line ID.

The corrector's `sources.go` converts ALTO with `formatcov.ALTOToMarkdown`, which sorts **blocks** and retains each block's contents. It does not use the same global line-order serialization. Its historical exact inputs remain unverified, so the source switch is not an experiment assigning all ordering differences to the LLM.

The study's local-block counterfactual uses those preserved IDs to compare recognition within the selected original block. It is deliberately narrower than reconstructing a full-page reading order. Strasbourg's short reference passages improve from 32.4% error in serialized order to 3.8% under local block grouping, before comparison with the edition (0.6%). Across 40 probability reference passages the analogous figures are 9.8%, 6.2% and 0.6%. On the 29 passages with archived first-round outputs, grouped-OCR error is 3.88% versus 0.29% for the archived output.

This supports two distinct actions: address export ordering deterministically, and measure the LLM's remaining recognition contribution against a grouped baseline. It does not prove that a particular deployed revision equals the local code, nor that a full reading-order repair is solved. The live behavior and local implementation are consistent. `implementation_audit.json` records local source hashes and an unverified deployment revision; text copies preserve the inspected implementation.

No application code was changed by this study.
