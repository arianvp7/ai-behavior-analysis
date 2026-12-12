-- Q6: which job titles do respondents report? Share of all respondents who answered Q6.
SELECT role,
       COUNT(*) AS respondents,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS pct_of_answered
FROM respondents
WHERE role IS NOT NULL
GROUP BY role
ORDER BY respondents DESC, role;
