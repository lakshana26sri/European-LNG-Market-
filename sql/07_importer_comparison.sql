SELECT reporter, substr(month,1,4)::INTEGER AS year,
       count(*) AS months_reported,
       CASE WHEN count(*)=12 THEN sum(volume_mcm) ELSE NULL END AS lng_mcm
FROM imports
WHERE product='G3200' AND partner='TOTAL' AND reporter IN ('BE','ES','FR','IT','NL')
GROUP BY 1,2 ORDER BY 1,2;
