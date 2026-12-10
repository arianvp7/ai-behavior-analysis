"""Reproducibility checks on the bundled dataset (runs in CI from a clean clone)."""
import pandas as pd
import pytest

from aiba import data, report, sql


@pytest.fixture(scope="module")
def real():
    responses, questions = data.load_survey()
    return responses, sql.run_all(sql.connect(responses, questions))


def test_bundled_data_checksum():
    assert data.sha256_of_uncompressed() == data.EXPECTED_SHA256


def test_row_count_matches_published_claim(real):
    responses, _ = real
    assert len(responses) == data.EXPECTED_ROWS == 23_859


def test_headline_numbers_are_reproducible(real):
    responses, r = real
    top = r["01_role_distribution"].iloc[0]
    assert (top["role"], int(top["respondents"])) == ("Student", 5253)
    ide = r["03_ide_usage"].set_index("ide")
    assert int(ide.loc["Jupyter/IPython", "respondents"]) == 14010
    # independent pandas computation of the same share
    cols = [c for c in responses.columns if c.startswith("Q13_Part_") and "OTHER" not in c]
    answered = responses[cols].notna().any(axis=1).sum()
    assert ide.loc["Jupyter/IPython", "pct_of_answered"] == round(100 * 14010 / answered, 1)


def test_every_query_returns_rows(real):
    _, r = real
    assert len(r) == 10
    assert all(len(df) > 0 for df in r.values())


def test_findings_numbers_come_from_results(real):
    responses, r = real
    md = report.findings_markdown(r, len(responses))
    assert "23,859" in md and "Student (5,253" in md
