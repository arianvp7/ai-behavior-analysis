"""Load the 2018 Kaggle ML & DS Survey and reshape it for analysis.

The raw file has one header row of column codes (Q1, Q6, Q13_Part_1, ...) followed by
one row of question text, then one row per respondent. Multi-select questions are spread
over one column per option (``Q13_Part_1`` ... ``Q13_Part_15``); a respondent who picked
an option has that option's text in the column, otherwise it is empty.
"""
from __future__ import annotations

import hashlib
import gzip
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data" / "kaggle_survey_2018_multiple_choice_responses.csv.gz"
EXPECTED_SHA256 = "a15f1a9603860f4cf51f86db7cd7fc8e97ac5485f5fdcdedbb64043518ef7cfd"
EXPECTED_ROWS = 23_859

# Single-choice questions used in the analysis, with readable names.
SINGLE_CHOICE = {
    "Q1": "gender",
    "Q2": "age",
    "Q3": "country",
    "Q4": "education",
    "Q6": "role",
    "Q7": "industry",
    "Q10": "employer_ml_adoption",
    "Q17": "primary_language",
    "Q24": "coding_experience",
    "Q26": "self_identifies_as_data_scientist",
}
# Multi-select questions: column prefix -> table name.
MULTI_SELECT = {"Q11_Part_": "activities", "Q13_Part_": "ide_usage"}

CODING_EXPERIENCE_ORDER = [
    "< 1 year", "1-2 years", "3-5 years", "5-10 years", "10-20 years",
    "20-30 years", "30-40 years", "40+ years",
    "I have never written code but I want to learn",
    "I have never written code and I do not want to learn",
]


def sha256_of_uncompressed(path: Path = DATA_FILE) -> str:
    h = hashlib.sha256()
    with gzip.open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_survey(path: Path = DATA_FILE) -> tuple[pd.DataFrame, pd.Series]:
    """Return (responses, question_text). ``responses`` has a 1-based ``respondent_id``."""
    raw = pd.read_csv(path, low_memory=False, dtype=str)
    questions = raw.iloc[0]
    responses = raw.iloc[1:].reset_index(drop=True)
    responses.insert(0, "respondent_id", range(1, len(responses) + 1))
    return responses, questions


def option_label(question_text: str) -> str:
    """'... - Selected Choice - Jupyter/IPython' -> 'Jupyter/IPython'."""
    return str(question_text).rsplit(" - ", 1)[-1].strip()


def single_choice_table(responses: pd.DataFrame) -> pd.DataFrame:
    cols = ["respondent_id", *[c for c in SINGLE_CHOICE if c in responses.columns]]
    return responses[cols].rename(columns=SINGLE_CHOICE)


def multi_select_long(responses: pd.DataFrame, questions: pd.Series, prefix: str) -> pd.DataFrame:
    """One row per (respondent, selected option). Labels come from the question-text row,
    so a column is labeled correctly even if nobody selected it."""
    cols = [c for c in responses.columns if c.startswith(prefix) and "OTHER_TEXT" not in c]
    rows = []
    for c in cols:
        label = option_label(questions[c])
        picked = responses.loc[responses[c].notna() & (responses[c].str.strip() != ""), "respondent_id"]
        rows.append(pd.DataFrame({"respondent_id": picked.to_numpy(), "option": label}))
    out = pd.concat(rows, ignore_index=True) if rows else pd.DataFrame(columns=["respondent_id", "option"])
    return out.sort_values(["respondent_id", "option"]).reset_index(drop=True)
