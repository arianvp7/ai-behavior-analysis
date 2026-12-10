-- Share of each role (≥ 300 respondents) with less than 2 years of coding-for-analysis experience
-- ("< 1 year" or "1-2 years"), among those who answered Q24.
SELECT role,
       COUNT(*) AS answered_q24,
       CAST(SUM(CASE WHEN coding_experience IN ('< 1 year', '1-2 years') THEN 1 ELSE 0 END) AS INTEGER) AS under_2_years,
       ROUND(100.0 * SUM(CASE WHEN coding_experience IN ('< 1 year', '1-2 years') THEN 1 ELSE 0 END) / COUNT(*), 1) AS pct_under_2_years
FROM respondents
WHERE role IS NOT NULL AND coding_experience IS NOT NULL
GROUP BY role
HAVING COUNT(*) >= 300
ORDER BY pct_under_2_years DESC, role;
