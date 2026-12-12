"""Streamlit dashboard over the same SQL results the analysis produces.

    streamlit run app.py
"""
from __future__ import annotations

import streamlit as st

from aiba import data, sql


@st.cache_data
def load_results():
    responses, questions = data.load_survey()
    con = sql.connect(responses, questions)
    return len(responses), sql.run_all(con)


st.set_page_config(page_title="Kaggle 2018 Survey — Roles, Tools & Activities", layout="wide")
st.title("Roles, tools and activities in the 2018 Kaggle ML & DS Survey")
st.caption("Data: Kaggle, CC BY-SA 4.0. Percentages use the respondents who answered each question.")

n, r = load_results()
roles = r["01_role_distribution"]
c1, c2, c3 = st.columns(3)
c1.metric("Respondents", f"{n:,}")
c2.metric("Most common title", roles.iloc[0]["role"])
c3.metric("Most-used IDE (last 5 yrs)", r["03_ide_usage"].iloc[0]["ide"])

st.subheader("Roles (Q6)")
st.bar_chart(roles.set_index("role")["respondents"].head(10))
st.subheader("Years writing code to analyze data (Q24)")
st.bar_chart(r["02_coding_experience"].set_index("coding_experience")["respondents"], sort=False)
st.subheader("IDEs used at work/school in the last 5 years (Q13, % of answerers)")
st.bar_chart(r["03_ide_usage"].set_index("ide")["pct_of_answered"].head(10))
st.subheader("Important activities (Q11, % of answerers)")
st.bar_chart(r["04_work_activities"].set_index("activity")["pct_of_answered"])
st.subheader("Do people with each title call themselves data scientists? (Q6 × Q26)")
st.dataframe(r["07_title_vs_self_identity"], use_container_width=True, hide_index=True)
st.subheader("Early-career share by role (Q6 × Q24)")
st.dataframe(r["06_early_career_share_by_role"], use_container_width=True, hide_index=True)
