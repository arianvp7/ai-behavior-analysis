-- Q13 (multi-select): IDEs used at work or school in the last 5 years.
-- Denominator = respondents who selected at least one option in Q13 (not all 23,859).
WITH answered AS (SELECT COUNT(DISTINCT respondent_id) AS n FROM ide_usage)
SELECT option AS ide,
       COUNT(DISTINCT respondent_id) AS respondents,
       ROUND(100.0 * COUNT(DISTINCT respondent_id) / (SELECT n FROM answered), 1) AS pct_of_answered
FROM ide_usage
GROUP BY option
ORDER BY respondents DESC, ide;
