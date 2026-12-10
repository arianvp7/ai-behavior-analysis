-- Top 3 IDEs within each of the five largest roles (share of that role's Q13 answerers).
WITH top_roles AS (
  SELECT role FROM respondents WHERE role IS NOT NULL
  GROUP BY role ORDER BY COUNT(*) DESC LIMIT 5
),
role_answerers AS (
  SELECT r.role, COUNT(DISTINCT u.respondent_id) AS n
  FROM ide_usage u JOIN respondents r USING (respondent_id)
  WHERE r.role IN (SELECT role FROM top_roles) GROUP BY r.role
),
counts AS (
  SELECT r.role, u.option AS ide, COUNT(DISTINCT u.respondent_id) AS respondents
  FROM ide_usage u JOIN respondents r USING (respondent_id)
  WHERE r.role IN (SELECT role FROM top_roles) GROUP BY r.role, u.option
)
SELECT c.role, c.ide, c.respondents,
       ROUND(100.0 * c.respondents / a.n, 1) AS pct_of_role_answerers,
       rank_in_role
FROM (SELECT *, ROW_NUMBER() OVER (PARTITION BY role ORDER BY respondents DESC, ide) AS rank_in_role FROM counts) c
JOIN role_answerers a USING (role)
WHERE rank_in_role <= 3
ORDER BY c.role, rank_in_role;
