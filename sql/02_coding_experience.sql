-- Q24: how long have respondents been writing code to analyze data? Ordered by experience, not by count.
SELECT r.coding_experience,
       COUNT(*) AS respondents,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS pct_of_answered
FROM respondents r
JOIN experience_order o USING (coding_experience)
GROUP BY r.coding_experience, o.sort_key
ORDER BY o.sort_key;
