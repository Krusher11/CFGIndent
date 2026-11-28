# Extra back matter

Extra figures and statistics for *Do format constraints hurt small LLMs? An empirical evaluation of constrained decoding on realistic nested extraction.* Each table and figure has its own PDF, exported from the paper's LaTeX source.

The exports retain the paper's captions, numerical values, significance markers and appendix numbering. Draft revision colours are removed, and page numbering starts at 1 in each PDF. References to sections and other tables retain their numbers in the paper. Tables C6 and C7 span multiple pages, with continuation headers.

## Supplementary tables from Appendix A

| Table | Contents | PDF |
| --- | --- | --- |
| A1 | Nesting-depth distribution of the 50-instance preliminary-study sample | [Dataset depth sample](table_A1_dataset_depth_sample.pdf) |
| A2 | Constraint cost under full, partial and zero grammar awareness | [Grammar awareness and constraint cost](table_A2_grammar_awareness_constraint_cost.pdf) |
| A3 | Constraint cost for the single-pass baseline and two-pass variants | [Two-pass constraint cost](table_A3_two_pass_constraint_cost.pdf) |
| A4 | Output similarity between Guidance and Outlines | [Cross-framework output similarity](table_A4_cross_framework_output_similarity.pdf) |
| A5 | Two-pass performance under neutral, JSON and NOJSON draft instructions | [Two-pass instruction variants](table_A5_two_pass_instruction_variants.pdf) |

## Statistics tables from Appendix C

| Table | Contents | PDF |
| --- | --- | --- |
| C6 | Per-model significance statistics, sample sizes, correction families, effect sizes and p-values | [Per-model significance statistics](table_C6_per_model_significance_statistics.pdf) |
| C7 | Group-level significance statistics across models and frameworks | [Group-level significance statistics](table_C7_group_level_significance_statistics.pdf) |
| C8 | Pairwise schema-depth comparisons for exact match and SLFS | [Schema-depth significance statistics](table_C8_schema_depth_significance_statistics.pdf) |
| C9 | Page's L trend tests across the cognitive-tax ladder | [Cognitive-tax trend statistics](table_C9_cognitive_tax_page_trend_statistics.pdf) |
| C10 | Group-level entropy comparisons at and after mask interventions | [Entropy significance statistics](table_C10_entropy_significance_statistics.pdf) |

Table numbers follow the current manuscript, including its continuous appendix-table counter: Appendix C begins with C6 after Appendix A's five tables.

## Supplementary figures from Appendix A

| Figure | Contents | PDF |
| --- | --- | --- |
| A1 | Selected prompt variant compared with the initial prompt | [Selected prompt example](figure_A1_selected_prompt_example.pdf) |
| A2 | Valid-JSON and SLFS changes across prompt variants | [Prompt ablation study](figure_A2_prompt_ablation_study.pdf) |

## Reproducing the PDFs

[export_appendices.py](export_appendices.py) extracts the rendered appendix tables and figures directly from `sn-article.tex` and compiles each separately with the paper's document class. It requires Python 3, pdfLaTeX with the paper's LaTeX packages, and Poppler's `pdfinfo` and `pdftotext` utilities. Python uses only its standard library.

From the CFGIndent repository root, with the paper in the neighbouring `schema-constraints-article` directory, run:

```bash
python3 "extra back matter/export_appendices.py" ../schema-constraints-article
```

The source directory must contain `sn-article.tex`, its current compiled `sn-article.aux`, `sn-jnl.cls`, and the `Pictures` directory. Compile the manuscript first after changing its numbering so the auxiliary labels are current. The paper source is maintained separately from this repository.

[manifest.json](manifest.json) records each PDF's source label, table or figure number, page count, starting page in the manuscript and SHA-256 checksum, together with checksums of the source files used for this export. The exporter checks compilation, resolved references, caption numbering and page-height overflow.
