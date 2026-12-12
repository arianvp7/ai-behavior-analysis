"""Unit tests on a hand-made 5-respondent survey: every expected value is computed by hand."""
from pathlib import Path

import pandas as pd
import pytest

from aiba import data, sql

FIXTURE = Path(__file__).parent / "fixtures" / "mini_survey.csv"


@pytest.fixture(scope="module")
def mini():
    responses, questions = data.load_survey(FIXTURE)
    return responses, questions, sql.connect(responses, questions)


def q(con, name):
    return sql.run_query(con, sql.SQL_DIR / f"{name}.sql")


def test_question_row_is_not_a_respondent(mini):
    responses, questions, _ = mini
    assert len(responses) == 5
    assert list(responses["respondent_id"]) == [1, 2, 3, 4, 5]
    assert questions["Q6"].startswith("Select the title")


def test_option_label_comes_from_question_text():
    assert data.option_label("Which IDEs - Selected Choice - Jupyter/IPython") == "Jupyter/IPython"


def test_multi_select_long_ignores_free_text_and_blank(mini):
    responses, questions, _ = mini
    long = data.multi_select_long(responses, questions, "Q13_Part_")
    assert len(long) == 6                       # 1 + 2 + 2 + 1 + 0 selections
    assert set(long["option"]) == {"Jupyter/IPython", "RStudio", "Vim"}
    assert "-1" not in set(long["option"])      # Q13_OTHER_TEXT is excluded


def test_role_distribution(mini):
    df = q(mini[2], "01_role_distribution")
    assert df.to_dict("records")[0] == {"role": "Data Scientist", "respondents": 2, "pct_of_answered": 40.0}
    assert dict(zip(df.role, df.respondents)) == {"Data Scientist": 2, "Student": 2, "Data Analyst": 1}


def test_coding_experience_is_in_experience_order(mini):
    df = q(mini[2], "02_coding_experience")
    assert list(df.coding_experience) == ["< 1 year", "1-2 years", "3-5 years", "5-10 years"]
    assert list(df.respondents) == [1, 2, 1, 1]


def test_ide_usage_uses_answerers_as_denominator(mini):
    df = q(mini[2], "03_ide_usage").set_index("ide")
    # 4 respondents answered Q13 (respondent 5 selected nothing): Jupyter 3/4, RStudio 2/4, Vim 1/4
    assert df.loc["Jupyter/IPython", "respondents"] == 3 and df.loc["Jupyter/IPython", "pct_of_answered"] == 75.0
    assert df.loc["RStudio", "pct_of_answered"] == 50.0
    assert df.loc["Vim", "pct_of_answered"] == 25.0


def test_activities(mini):
    df = q(mini[2], "04_work_activities").set_index("activity")
    assert df.loc["Analyze and understand data", "respondents"] == 3
    assert df.loc["Analyze and understand data", "pct_of_answered"] == 100.0   # 3 of 3 answerers


def test_title_vs_identity_needs_300_answers(mini):
    assert q(mini[2], "07_title_vs_self_identity").empty   # fixture roles are far below the 300 threshold


def test_sql_matches_pandas(mini):
    responses, _, con = mini
    sql_counts = q(con, "01_role_distribution").set_index("role")["respondents"].to_dict()
    assert sql_counts == responses["Q6"].value_counts().to_dict()
