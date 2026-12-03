# Research Analysis

This is the canonical home for the project's two retained analysis areas, with a pointer to the title-page study's independent repository. Each retained area starts with its own `README.md` and uses the same compact vocabulary:

- `data/`: retained evidence or analysis-ready source tables;
- `scripts/`: code that regenerates retained results;
- `results/`: conclusions, final tables, and final figures actually worth reading.

## Areas

- [`edition_classification/`](edition_classification/README.md): final reviewed subject classifications.
- [`title_pages/`](title_pages/README.md): navigation pointer to the independent `euclid-title-pages-research` repository, containing the title-page study and paper.
- [`dotted_lines/`](dotted_lines/README.md): dotted-line conclusions and evidence tables.

Intermediate runs, review queues, abandoned questions, unused figures, superseded analysis versions, and logs are intentionally excluded. The title-page manuscript, presentation, style guide, LaTeX sources, and analysis now live together in the separate repository; see the [move notice](title_pages/README.md).

Frozen study memberships live with the data they govern: `edition_classification/data/` and `dotted_lines/data/`. Run `python3 research_analysis/common/scripts/check_base_keys.py` after adding or modifying metadata. The title-page repository maintains its own frozen inputs and integrity checker.
