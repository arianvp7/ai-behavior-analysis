"""DuckDB SQL layer: loads the survey into tables and runs the queries in ``sql/``."""
from __future__ import annotations

from pathlib import Path

import duckdb
import pandas as pd

from . import data

SQL_DIR = data.ROOT / "sql"


def connect(responses: pd.DataFrame, questions: pd.Series) -> duckdb.DuckDBPyConnection:
    """In-memory database with three tables:
    respondents(respondent_id, gender, age, country, education, role, industry, ...)
    ide_usage(respondent_id, option)   -- Q13, IDEs used at work/school in the last 5 years
    activities(respondent_id, option)  -- Q11, important activities in the respondent's role
    """
    con = duckdb.connect()
    respondents = data.single_choice_table(responses)
    con.register("respondents_df", respondents)
    con.execute("CREATE TABLE respondents AS SELECT * FROM respondents_df")
    for prefix, table in data.MULTI_SELECT.items():
        long = data.multi_select_long(responses, questions, prefix)
        con.register(f"{table}_df", long)
        con.execute(f"CREATE TABLE {table} AS SELECT * FROM {table}_df")
    order = pd.DataFrame({"coding_experience": data.CODING_EXPERIENCE_ORDER, "sort_key": range(len(data.CODING_EXPERIENCE_ORDER))})
    con.register("experience_order_df", order)
    con.execute("CREATE TABLE experience_order AS SELECT * FROM experience_order_df")
    return con


def query_files(sql_dir: Path = SQL_DIR) -> list[Path]:
    return sorted(sql_dir.glob("*.sql"))


def run_query(con: duckdb.DuckDBPyConnection, path: Path) -> pd.DataFrame:
    return con.execute(path.read_text(encoding="utf-8")).df()


def run_all(con: duckdb.DuckDBPyConnection, sql_dir: Path = SQL_DIR) -> dict[str, pd.DataFrame]:
    return {p.stem: run_query(con, p) for p in query_files(sql_dir)}
