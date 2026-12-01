# Extra back matter

Experimental prompts, extra figures and statistics for *Do format constraints hurt small LLMs? An empirical evaluation of constrained decoding on realistic nested extraction.* Each table and figure has its own PDF, exported from the paper's LaTeX source.

Each PDF has a descriptive title without the paper's appendix lettering or table and figure numbers. Numerical values and significance markers are retained, draft revision colours are removed, and page numbering starts at 1 in each PDF. The per-model and group-level statistics span multiple pages, with descriptive continuation headers.

## Experimental prompts

Experimental prompts are available as a [PDF](experimental_prompts.pdf), [Markdown](experimental_prompts.md) and [LaTeX source](experimental_prompts.tex).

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
