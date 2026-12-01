# Extra back matter

Experimental prompts, extra figures and statistics for *Do format constraints hurt small LLMs? An empirical evaluation of constrained decoding on realistic nested extraction.* Each table and figure has its own PDF, exported from the paper's LaTeX source.

Each PDF has a descriptive title without the paper's appendix lettering or table and figure numbers. Numerical values and significance markers are retained, draft revision colours are removed, and page numbering starts at 1 in each PDF. The per-model and group-level statistics span multiple pages, with descriptive continuation headers.

## Experimental prompts

Experimental prompts are available as a [PDF](experimental_prompts.pdf), [Markdown](experimental_prompts.md) and [LaTeX source](experimental_prompts.tex).

To rebuild the prompts PDF, run from the repository root:

```bash
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="extra back matter" "extra back matter/experimental_prompts.tex"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="extra back matter" "extra back matter/experimental_prompts.tex"
```

The table and figure exporter and its manifest below cover the table and figure PDFs only.

## Supplementary tables

| PDF | Contents |
| --- | --- |
| [Dataset depth sample](table_dataset_depth_sample.pdf) | Nesting-depth distribution of the 50-instance preliminary-study sample |
| [Grammar awareness and constraint cost](table_grammar_awareness_constraint_cost.pdf) | Constraint cost under full, partial and zero grammar awareness |
| [Two-pass constraint cost](table_two_pass_constraint_cost.pdf) | Constraint cost for the single-pass baseline and two-pass variants |
| [Cross-framework output similarity](table_cross_framework_output_similarity.pdf) | Output similarity between Guidance and Outlines |
| [Two-pass instruction variants](table_two_pass_instruction_variants.pdf) | Two-pass performance under neutral, JSON and NOJSON draft instructions |

## Statistics tables

| PDF | Contents |
| --- | --- |
| [Per-model significance statistics](table_per_model_significance_statistics.pdf) | Per-model significance statistics, sample sizes, correction families, effect sizes and p-values |
| [Group-level significance statistics](table_group_level_significance_statistics.pdf) | Group-level significance statistics across models and frameworks |
| [Schema-depth significance statistics](table_schema_depth_significance_statistics.pdf) | Pairwise schema-depth comparisons for exact match and SLFS |
| [Cognitive-tax trend statistics](table_cognitive_tax_page_trend_statistics.pdf) | Page's L trend tests across the cognitive-tax ladder |
| [Entropy significance statistics](table_entropy_significance_statistics.pdf) | Group-level entropy comparisons at and after mask interventions |

## Supplementary figures

| PDF | Contents |
| --- | --- |
| [Selected prompt example](figure_selected_prompt_example.pdf) | Selected prompt variant compared with the initial prompt |
| [Prompt ablation study](figure_prompt_ablation_study.pdf) | Valid-JSON and SLFS changes across prompt variants |

## Reproducing the PDFs

[export_appendices.py](export_appendices.py) extracts the rendered appendix tables and figures directly from `sn-article.tex` and compiles each separately with the paper's document class. It requires Python 3, pdfLaTeX with the paper's LaTeX packages, and Poppler's `pdfinfo` and `pdftotext` utilities. Python uses only its standard library.

From the CFGIndent repository root, with the paper in the neighbouring `schema-constraints-article` directory, run:

```bash
python3 "extra back matter/export_appendices.py" ../schema-constraints-article
```

The source directory must contain `sn-article.tex`, `sn-jnl.cls`, and the `Pictures` directory. The paper source is maintained separately from this repository.

[manifest.json](manifest.json) records each PDF's descriptive title, source label, page count and SHA-256 checksum, together with checksums of the source files used for this export. The exporter checks compilation, descriptive titles, removal of manuscript numbering and page-height overflow.
