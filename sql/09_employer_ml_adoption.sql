-- Q10: does the respondent's employer use machine learning? (respondents who answered)
SELECT employer_ml_adoption,
       COUNT(*) AS respondents,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS pct_of_answered
FROM respondents
WHERE employer_ml_adoption IS NOT NULL
GROUP BY employer_ml_adoption
ORDER BY respondents DESC;
