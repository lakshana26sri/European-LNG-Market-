WITH totals AS (
 SELECT substr(month,1,4) AS year, sum(volume_mcm) AS total_mcm, count(*) AS months
 FROM imports WHERE reporter='EU27_2020' AND product='G3200' AND partner='TOTAL'
 GROUP BY 1 HAVING count(*)=12
), partner_totals AS (
 SELECT substr(month,1,4) AS year, partner, max(partner_label) AS partner_label,
        sum(volume_mcm) AS volume_mcm, count(*) AS reported_months
 FROM imports WHERE reporter='EU27_2020' AND product='G3200' AND regexp_full_match(partner,'[A-Z]{2}')
 GROUP BY 1,2
), shares AS (
 SELECT p.*,t.total_mcm,100*p.volume_mcm/t.total_mcm AS share_pct,
        rank() OVER (PARTITION BY p.year ORDER BY p.volume_mcm DESC) AS partner_rank
 FROM partner_totals p JOIN totals t USING(year)
)
SELECT * FROM shares ORDER BY year,partner_rank;
