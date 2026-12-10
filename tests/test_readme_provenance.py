"""Every number in the README Findings table must appear in a generated output (no hand-typed results)."""
import re
from pathlib import Path

from aiba import data, report, sql

ROOT = Path(__file__).resolve().parent.parent
NUM = re.compile(r"\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?")   # 5,253 · 63.2 · 23859


def _norm(s: str) -> str:
    s = s.replace(",", "")
    return s[:-2] if s.endswith(".0") else s


def test_readme_findings_are_backed_by_outputs():
    responses, questions = data.load_survey()
    results = sql.run_all(sql.connect(responses, questions))
    produced = {_norm(n) for n in NUM.findall(report.findings_markdown(results, len(responses)))}
    for df in results.values():
        for v in df.to_numpy().ravel():
            produced.add(_norm(str(v)))
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    findings = readme.split("## Findings", 1)[1].split("\n## ", 1)[0]
    rows = [l for l in findings.splitlines() if l.startswith("|") and not l.startswith(("| Finding", "|---"))]
    cited = set()
    for row in rows:
        row = re.sub(r"`[^`]*`", "", row)            # query names
        row = re.sub(r"\bQ\d+\b", "", row)           # question codes
        row = re.sub(r"under 2 years|five largest|#2", "", row)
        cited |= {_norm(n) for n in NUM.findall(row)}
    missing = sorted(cited - produced)
    assert cited, "no numbers found in README findings"
    assert not missing, f"README cites numbers not produced by the analysis: {missing}"
