SELECT substr(month,6,2)::INTEGER AS month_number, avg(volume_mcm) AS mean_import_mcm,
       count(*) AS observations
FROM imports WHERE reporter='EU27_2020' AND product='G3200' AND partner='TOTAL'
AND month BETWEEN '2021-01' AND '2025-12'
GROUP BY 1 ORDER BY 1;
