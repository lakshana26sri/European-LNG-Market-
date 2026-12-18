WITH years AS (
 SELECT product, substr(month,1,4)::INTEGER AS year, count(*) AS months,
        sum(volume_mcm) AS volume_mcm
 FROM imports WHERE reporter='EU27_2020' AND partner='TOTAL'
 GROUP BY 1,2
), pivoted AS (
 SELECT calendar.year, max(volume_mcm) FILTER (WHERE product='G3200' AND months=12) AS lng_mcm,
        max(volume_mcm) FILTER (WHERE product='G3000' AND months=12) AS gas_mcm
 FROM generate_series(2019,2025) AS calendar(year) LEFT JOIN years ON calendar.year=years.year GROUP BY 1
)
SELECT *,100*lng_mcm/nullif(gas_mcm,0) AS lng_share_pct,
       100*(lng_mcm/lag(lng_mcm) OVER (ORDER BY year)-1) AS lng_yoy_pct
FROM pivoted ORDER BY year;
