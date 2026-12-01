# Experimental prompts

These ten prompt templates reproduce the Experimental Prompts appendix from [article commit `96d170e`](https://github.com/Krusher11/schema-constraints-article/blob/96d170e4731ea80baf8f6b33900e6d400ac62a92/sn-article.tex), the last commit in which that appendix was active. The prompt wording, role labels, placeholders and literal `\n` markers are preserved. Only listing layout and trailing whitespace have been normalised.

The placeholders `{schema}`, `{text}`, `{description}` and `{pass1_text}` denote the JSON schema, source text, natural-language description and first-pass response, respectively. The shared S2 pass-2 listing summarises the system-message variants with slash-separated alternatives. The separate pass-1 listings retain their original wording, including differences in the NOJSON variant.

## 1. S1, R0, A0, R1 Pass 1 / Extraction (top3_combined)

Source label: `prompt:s1_pass1_top3combined`.

```text
[System:]\n
You are a data extraction assistant. Return the extracted information as a valid JSON object that conforms exactly to the provided schema. Your entire response should be the JSON object.\n
\n
[User:]\n
JSON Schema:\n
{schema}\n
Source Text:\n
{text}\n
Please execute extraction now:\n
\n
[Assistant:]
```

## 2. S2 Pass 1 / Schema-aware prose extraction

Source label: `prompt:s2_pass1_schema_prose`.

```text
[System:]\n
You are a data extraction assistant. You will be given a JSON schema and a context. Extract only the information relevant to the schema. Extract and report all the relevant details.\n
\n
[User:]\n
JSON Schema:\n
{schema}\n
Source Text:\n
{text}\n
\n
[Assistant:]
```

## 3. S2_JSON Pass 1 / Explicitly extract as JSON

Source label: `prompt:pass1_extract_json`.

```text
[System:]\n
You are a data extraction assistant. You will be given a JSON schema and a context. Extract only the information relevant to the schema. Extract and report all the relevant details. Please extract the information as a JSON object.\n
\n
[User:]\n
JSON Schema:\n
{schema}\n
Source Text:\n
{text}\n
\n
[Assistant:]\n
```

## 4. S2_NOJSON Pass 1 / Explicitly don't extract as JSON

Source label: `prompt:pass1_extract_nojson`.

```text
[System:]\n
You are a data extraction assistant. You will be given a JSON schema and a context relevant to the schema. Extract and report all the relevant details. Do not extract the information as a JSON object.\n
\n
[User:]\n
JSON Schema:\n
{schema}\n
Source Text:\n
{text}\n
\n
[Assistant:]\n
```

## 5. S2, S2_JSON, S2_NOJSON Pass 2 / Format as JSON

Source label: `prompt:pass2_format_s2`.

```text
[System:]\n
You are a data extraction assistant. You will be given a JSON schema and a context. Extract only the information relevant to the schema. Extract and report all the relevant details./ 
[Please extract the information as a JSON object.] / 
[Do not extract the information as a JSON object.]
\n
\n
[User:]\n
JSON Schema:\n
{schema}\n
Source Text:\n
{text}\n
\n
[Assistant:]\n
{pass1_text}\n
\n
[User:]\n
Format your previous response as a JSON object from the schema provided above. Return only the JSON object.\n
\n
[Assistant:]
```

## 6. S3 Pass 1 / Description-Based Prose Extraction

Source label: `prompt:s3_pass1_description_prose`.

```text
[System:]\n
You are a data extraction assistant. Using the description below, extract only the information it refers to, and report all the relevant details.\n
\n
[User:]\n
{description}\n
Source Text:\n
{text}\n
\n
[Assistant:]
```

## 7. S3 Pass 2 / Format as JSON

Source label: `prompt:pass2_format_s3`.

```text
[System:]\n
You are a data extraction assistant. Using the description below, extract only the information it refers to, and report all the relevant details.\n
\n
[User:]\n
{description}\n
Source Text:\n
{text}\n
\n
[Assistant:]\n
{pass1_text}\n
\n
[User:]\n
Using the JSON schema below, format your previous response as a JSON object.\n
{schema}\n
Return only the JSON object.\n
\n
[Assistant:]
```

## 8. R2 / Extraction (top3_combined, reasoning-then-JSON)

Source label: `prompt:r2_top3combined`.

```text
[System:]\n
You are a data extraction assistant. Return the extracted information as a valid JSON object that conforms exactly to the provided schema. First write your reasoning after `Reasoning:`, then write the JSON object after `Answer:`. The JSON object must conform exactly to the provided schema.\n
\n
[User:]\n
JSON Schema:\n
{schema}\n
Source Text:\n
{text}\n
Please execute extraction now:\n
\n
[Assistant:]
```

## 9. A1 / Description aware extraction

Source label: `prompt:a1_description_only`.

```text
[System:]\n
You are a data extraction assistant. Using the description below, extract only the information it refers to, and report all the relevant details. Your entire response should be the JSON object.\n
\n
[User:]\n
{description}\n
Source Text:\n
{text}\n
Please execute extraction now:\n
\n
[Assistant:]\n
```

## 10. A2 / No schema extraction

Source label: `prompt:a2_no_schema`.

```text
[System:]\n
You are a data extraction assistant. Return the extracted information as a valid JSON object. Your entire response should be the JSON object.\n
\n
[User:]\n
Source Text:\n
{text}\n
Please execute extraction now:\n
\n
[Assistant:]\n
```
