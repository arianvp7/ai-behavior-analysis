"""Run the full, reproducible analysis: verify data → SQL queries → CSV results → charts → findings.

    python analysis.py            # everything
    python analysis.py --no-charts
"""
from __future__ import annotations

import argparse
import sys

from aiba import data, report, sql


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--no-charts", action="store_true", help="skip PNG charts")
    args = parser.parse_args(argv)

    if not data.DATA_FILE.exists():
        print(f"Missing data file: {data.DATA_FILE}", file=sys.stderr)
        return 1
    digest = data.sha256_of_uncompressed()
    if digest != data.EXPECTED_SHA256:
        print(f"Data checksum mismatch: {digest} (expected {data.EXPECTED_SHA256})", file=sys.stderr)
        return 1

    responses, questions = data.load_survey()
    con = sql.connect(responses, questions)
    results = sql.run_all(con)
    report.write_outputs(results, n_respondents=len(responses))
    if not args.no_charts:
        report.save_charts(results)
    print(report.findings_markdown(results, len(responses)))
    print(f"Wrote {len(results)} query results to {report.OUTPUT_DIR / 'sql'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
