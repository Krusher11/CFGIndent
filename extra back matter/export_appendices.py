#!/usr/bin/env python3
"""Export each rendered appendix table and figure using the paper's LaTeX."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile


ASSETS = {
    "tab:deepjson-depth": ("dataset_depth_sample", "Dataset depth sample"),
    "tab:conjecture_4_constraint_cost": ("grammar_awareness_constraint_cost", "Grammar awareness and constraint cost"),
    "tab:conjecture_3_constraint_cost": ("two_pass_constraint_cost", "Two-pass constraint cost"),
    "tab:s2json_similarity_summary": ("cross_framework_output_similarity", "Cross-framework output similarity"),
    "tab:s2variantscores_table1": ("two_pass_instruction_variants", "Two-pass instruction variants"),
    "tab:appendix_1": ("per_model_significance_statistics", "Per-model significance statistics"),
    "tab:appendix_10": ("group_level_significance_statistics", "Group-level significance statistics"),
    "tab:appendix_2": ("schema_depth_significance_statistics", "Schema-depth significance statistics"),
    "tab:appendix_4": ("cognitive_tax_page_trend_statistics", "Cognitive-tax trend statistics"),
    "tab:conjecture_3_group_significance": ("entropy_significance_statistics", "Entropy significance statistics"),
    "fig:prompt_example": ("selected_prompt_example", "Selected prompt example"),
    "fig:prompt_study": ("prompt_ablation_study", "Prompt ablation study"),
}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def uncomment(text):
    # TeX treats an unescaped percent sign and the rest of its line as a comment.
    return re.sub(r"(?<!\\)%[^\n]*", "", text)


def extract_assets(appendices):
    pattern = r"\\begin\{(table|longtable|figure)\}(?:\[[^\]]*\])?"
    for match in re.finditer(pattern, appendices):
        environment = match[1]
        start = match.start()
        end_marker = "\\end{" + environment + "}"
        end = appendices.index(end_marker, match.end()) + len(end_marker)
        if environment == "longtable":
            # Both longtables have scoped settings immediately before them.
            start = appendices.rindex(r"\begingroup", 0, start)
            end = appendices.index(r"\endgroup", end) + len(r"\endgroup")
        block = appendices[start:end]
        labels = re.findall(r"\\label\{([^}]+)\}", block)
        if len(labels) != 1:
            raise ValueError(f"Expected one label in {environment}, got {labels}")
        yield labels[0], environment, block


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "paper", type=Path,
        help="Directory containing sn-article.tex, sn-jnl.cls and Pictures",
    )
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    source = args.paper.resolve()
    output = args.output.resolve()
    for tool in ("pdflatex", "pdfinfo", "pdftotext"):
        if not shutil.which(tool):
            parser.error(f"Required executable is missing: {tool}")
    for filename in ("sn-article.tex", "sn-jnl.cls"):
        if not (source / filename).is_file():
            parser.error(f"Missing source file: {source / filename}")
    output.mkdir(parents=True, exist_ok=True)
    tex = (source / "sn-article.tex").read_text()
    preamble = tex.split(r"\begin{document}", 1)[0]
    appendices = uncomment(tex.split(r"\begin{appendices}", 1)[1].split(
        r"\end{appendices}", 1)[0])
    assets = list(extract_assets(appendices))
    if {label for label, _, _ in assets} != set(ASSETS):
        raise ValueError("The appendix asset list changed; update ASSETS before exporting")
    manifest_path = output / "manifest.json"
    previous_assets = json.loads(manifest_path.read_text())["assets"] if manifest_path.exists() else []
    records = []
    dependencies = {"sn-article.tex", "sn-jnl.cls"}
    with tempfile.TemporaryDirectory(prefix="cfgindent-appendices-") as temporary:
        work = Path(temporary)
        # Keep source-relative image paths and document-class lookup intact.
        (work / "Pictures").symlink_to(source / "Pictures", target_is_directory=True)
        environment = os.environ.copy()
        environment["TEXINPUTS"] = str(source) + os.pathsep + environment.get("TEXINPUTS", "")
        for label, kind, block in assets:
            counter = "figure" if kind == "figure" else "table"
            slug, title = ASSETS[label]
            stem = f"{counter}_{slug}"
            block = re.sub(
                r"\\begin\{(table|figure)\}(?:\[[^\]]*\])?",
                lambda m: "\\begin{" + m[1] + "}[!ht]", block,
            )
            # Standalone readers identify assets by their descriptive titles.
            block = block.replace(
                r"Section~\ref{subsec:metrics} and Appendix~\ref{app:constraint_cost}",
                "the paper's metrics and constraint cost decomposition sections",
            ).replace(
                r"Table~\ref{tab:appendix_10}",
                r"\emph{Group-level significance statistics}",
            )
            block = re.sub(
                r"Table \\ref\*\{[^}]+\} continued",
                lambda _: title + " (continued)", block,
            )
            if re.search(r"\\ref\*?\{", block):
                raise ValueError(f"Unresolved manuscript cross-reference in {label}")
            for graphic in re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", block):
                dependencies.add(graphic)
            setup = (
                "\n\\captionsetup{labelformat=empty}\n"
                "\\renewcommand{\\edit}[1]{#1}\n"
                "\\renewcommand{\\tempedits}[1]{#1}\n"
                "\\providecommand{\\sigmark}{\\textsuperscript{*}}\n"
                "\\providecommand{\\dagmark}{\\textsuperscript{\\textdagger}}\n"
                "\\hypersetup{draft,pdftitle={" + title + "}}\n"
                "\\begin{document}\n"
                "\\makeatletter\n"
                "\\def\\ps@plain{\\let\\@oddhead\\@empty\\let\\@evenhead\\@empty"
                "\\def\\@oddfoot{\\hfil\\thepage\\hfil}\\let\\@evenfoot\\@oddfoot}\n"
                "\\makeatother\n"
                "\\pagestyle{plain}\n"
                "\\makeatletter\\setlength{\\@fptop}{0pt}\\makeatother\n"
                "\\section*{" + title + "}\n"
            )
            (work / f"{stem}.tex").write_text(preamble + setup + block + "\n\\end{document}\n")
            # Longtable column widths need repeat passes.
            for _ in range(3):
                result = subprocess.run(
                    ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", f"{stem}.tex"],
                    cwd=work, env=environment, text=True, capture_output=True,
                )
                if result.returncode:
                    raise RuntimeError(f"Build failed for {stem}:\n{result.stdout[-6000:]}")
            log = (work / f"{stem}.log").read_text()
            if re.search(r"(?:Reference .* undefined|There were undefined references|Label\(s\) may have changed|Table widths have changed)", log):
                raise RuntimeError(f"Unresolved references or layout in {stem}")
            # Reject a page that cannot fit its contents. Small source-table width
            # warnings are retained so exported table geometry matches the paper.
            if "Overfull \\vbox" in log or "Float too large for page" in log:
                raise RuntimeError(f"Contents exceed the page height in {stem}")
            pdf = work / f"{stem}.pdf"
            info = subprocess.check_output(["pdfinfo", str(pdf)], text=True)
            pages = int(re.search(r"^Pages:\s+(\d+)", info, re.M)[1])
            text = subprocess.check_output(["pdftotext", "-layout", str(pdf), "-"], text=True)
            if title not in " ".join(text.split()):
                raise RuntimeError(f"Missing descriptive title in {stem}")
            if re.search(r"\b(?:Table|Fig\.|Figure|Appendix)\s+[A-Z]\d*\b", text):
                raise RuntimeError(f"Manuscript numbering remains in {stem}")
            shutil.copy2(pdf, output / pdf.name)
            records.append({
                "file": pdf.name, "kind": counter, "title": title, "label": label,
                "pages": pages,
                "sha256": digest(output / pdf.name),
            })
            print(f"Exported {pdf.name} ({pages} page{'s' if pages != 1 else ''})", flush=True)
    manifest_path.write_text(json.dumps({
        "source": "schema-constraints-article/sn-article.tex",
        "paper_title": "Do format constraints hurt small LLMs? An empirical evaluation of constrained decoding on realistic nested extraction.",
        "source_sha256": {name: digest(source / name) for name in sorted(dependencies)},
        "presentation": "One PDF per table or figure, identified by descriptive title. Manuscript numbering and revision colours removed; numerical values and significance markers retained; pagination restarts per PDF.",
        "assets": records,
    }, indent=2) + "\n")
    # Remove only superseded PDFs recorded in this folder's previous manifest.
    current_files = {asset["file"] for asset in records}
    for asset in previous_assets:
        name = asset["file"]
        if asset["label"] in ASSETS and name not in current_files:
            if Path(name).name != name or not name.endswith(".pdf"):
                raise ValueError(f"Invalid previous PDF filename: {name}")
            (output / name).unlink(missing_ok=True)


if __name__ == "__main__":
    main()
