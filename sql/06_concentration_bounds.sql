WITH totals AS (
 SELECT substr(month,1,4) AS year, sum(volume_mcm) AS total_mcm, count(*) AS months
 FROM imports WHERE reporter='EU27_2020' AND product='G3200' AND partner='TOTAL'
 GROUP BY 1 HAVING count(*)=12
), country AS (
 SELECT substr(month,1,4) AS year, partner, sum(volume_mcm) AS mcm
 FROM imports WHERE reporter='EU27_2020' AND product='G3200' AND regexp_full_match(partner,'[A-Z]{2}')
 GROUP BY 1,2
), measured AS (
 SELECT t.year,t.total_mcm,sum(c.mcm) AS named_mcm,
        sum(pow(100*c.mcm/t.total_mcm,2)) AS named_hhi,
        max(100*c.mcm/t.total_mcm) AS largest_named_share_pct
 FROM totals t JOIN country c USING(year) GROUP BY 1,2
)
SELECT *,100*(total_mcm-named_mcm)/total_mcm AS unexplained_pct,
 CASE WHEN named_mcm <= total_mcm*1.001 THEN named_hhi END AS hhi_lower_bound,
 CASE WHEN named_mcm <= total_mcm*1.001 THEN named_hhi + pow(100*greatest(total_mcm-named_mcm,0)/total_mcm,2)
       + 2*largest_named_share_pct*(100*greatest(total_mcm-named_mcm,0)/total_mcm) END AS hhi_upper_bound
FROM measured ORDER BY year;
