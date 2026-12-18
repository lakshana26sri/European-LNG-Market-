WITH observed AS (
  SELECT * FROM imports WHERE reporter='EU27_2020' AND product IN ('G3000','G3200') AND partner='TOTAL'
)
SELECT product, substr(month,1,4) AS year, count(*) AS months_reported,
       CASE WHEN count(*)=12 THEN 'complete' ELSE 'incomplete' END AS coverage
FROM observed GROUP BY 1,2 ORDER BY 1,2;
