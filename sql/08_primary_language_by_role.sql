-- Q17: most-used programming language within each of the five largest roles.
WITH top_roles AS (
  SELECT role FROM respondents WHERE role IS NOT NULL
  GROUP BY role ORDER BY COUNT(*) DESC LIMIT 5
),
counts AS (
  SELECT role, primary_language, COUNT(*) AS respondents,
         SUM(COUNT(*)) OVER (PARTITION BY role) AS role_total
  FROM respondents
  WHERE role IN (SELECT role FROM top_roles) AND primary_language IS NOT NULL
  GROUP BY role, primary_language
)
SELECT role, primary_language, respondents, ROUND(100.0 * respondents / role_total, 1) AS pct_of_role
FROM (SELECT *, ROW_NUMBER() OVER (PARTITION BY role ORDER BY respondents DESC, primary_language) AS rk FROM counts)
WHERE rk = 1
ORDER BY respondents DESC;
