-- Q3: ten most common countries of residence.
SELECT country, COUNT(*) AS respondents,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS pct_of_answered
FROM respondents
WHERE country IS NOT NULL
GROUP BY country
ORDER BY respondents DESC, country
LIMIT 10;
