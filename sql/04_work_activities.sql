-- Q11 (multi-select): activities that are an important part of the respondent's role.
-- Denominator = respondents who selected at least one Q11 option.
WITH answered AS (SELECT COUNT(DISTINCT respondent_id) AS n FROM activities)
SELECT option AS activity,
       COUNT(DISTINCT respondent_id) AS respondents,
       ROUND(100.0 * COUNT(DISTINCT respondent_id) / (SELECT n FROM answered), 1) AS pct_of_answered
FROM activities
GROUP BY option
ORDER BY respondents DESC, activity;
