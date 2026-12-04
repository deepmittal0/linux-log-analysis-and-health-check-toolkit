-- Aggregate example service errors by unit.
SELECT unit,SUM(severity='ERROR') AS errors,COUNT(*) AS entries
FROM observations
GROUP BY unit
ORDER BY errors DESC,unit;
