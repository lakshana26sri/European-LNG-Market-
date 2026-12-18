SELECT i.month, i.volume_mcm AS lng_imports_mcm, p.usd_per_mmbtu
FROM imports i LEFT JOIN prices p USING(month)
WHERE i.reporter='EU27_2020' AND i.product='G3200' AND i.partner='TOTAL'
AND i.month BETWEEN '2021-01' AND '2025-12'
ORDER BY i.month;
