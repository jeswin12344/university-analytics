INSERT INTO requests SELECT request_id,service_id,request_date,status,resolution_hours,satisfaction FROM (
 SELECT r.*,ROW_NUMBER() OVER(PARTITION BY request_id ORDER BY rowid) AS rn FROM raw_requests r
 WHERE service_id IN (SELECT service_id FROM services) AND (resolution_hours IS NULL OR resolution_hours>=0) AND (status!='Closed' OR (resolution_hours IS NOT NULL AND satisfaction IS NOT NULL))
) WHERE rn=1;
CREATE VIEW service_kpis AS SELECT s.service_name,COUNT(*) AS requests,SUM(r.status='Closed') AS closed,ROUND(AVG(CASE WHEN status='Closed' THEN resolution_hours END),1) AS avg_hours,ROUND(AVG(CASE WHEN status='Closed' THEN satisfaction END),2) AS avg_satisfaction FROM requests r JOIN services s USING(service_id) GROUP BY s.service_name;
CREATE VIEW monthly_kpis AS SELECT substr(request_date,1,7) AS month,COUNT(*) AS requests,SUM(status='Closed') AS closed FROM requests GROUP BY 1 ORDER BY 1;
