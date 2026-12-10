-- Q26 vs Q6: do people with a given title consider themselves data scientists?
-- pct_yes = "Definitely yes" + "Probably yes", among that role's Q26 answerers (roles with ≥ 300 answers).
SELECT role,
       COUNT(*) AS answered_q26,
       ROUND(100.0 * SUM(CASE WHEN self_identifies_as_data_scientist IN ('Definitely yes', 'Probably yes') THEN 1 ELSE 0 END) / COUNT(*), 1) AS pct_yes
FROM respondents
WHERE role IS NOT NULL AND self_identifies_as_data_scientist IS NOT NULL
GROUP BY role
HAVING COUNT(*) >= 300
ORDER BY pct_yes DESC, role;
