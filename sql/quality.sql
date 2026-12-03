CREATE VIEW quality_issues AS
SELECT request_id,'duplicate_id' AS issue FROM raw_requests WHERE request_id IN (SELECT request_id FROM raw_requests GROUP BY request_id HAVING COUNT(*)>1)
UNION ALL SELECT request_id,'unknown_service' FROM raw_requests WHERE service_id NOT IN (SELECT service_id FROM services)
UNION ALL SELECT request_id,'negative_resolution' FROM raw_requests WHERE resolution_hours<0
UNION ALL SELECT request_id,'missing_closed_metrics' FROM raw_requests WHERE status='Closed' AND (resolution_hours IS NULL OR satisfaction IS NULL);
