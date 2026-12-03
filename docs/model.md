# Model and lineage
Conceptual: service categories receive service requests. Logical: Service 1 → many Request; request ID identifies one request. Physical: SQLite `services` and `requests`, with integer primary and foreign keys, text dates and status, numeric resolution and satisfaction. Raw staging intentionally permits invalid records.

```mermaid
erDiagram
 SERVICES ||--o{ REQUESTS : receives
 SERVICES { int service_id PK }
 REQUESTS { int request_id PK }
```

| Field | Meaning / rule |
|---|---|
| request_id | Unique request identifier after cleaning |
| service_id | References service lookup |
| service_name | Human-readable category |
| request_date | Synthetic creation date, ISO YYYY-MM-DD |
| status | Open or Closed |
| resolution_hours | Nonnegative hours; null for open requests |
| satisfaction | Integer 1–5; null for open requests |

Lineage: services.csv → services; requests_raw.csv → raw_requests → quality_issues and requests → service_kpis/monthly_kpis → outputs CSV and index.html. Duplicate policy: retain first valid occurrence; real deployments require a documented business tie-breaker. Closed requests must have metrics; negative resolution and unknown services are rejected. Production improvements: date format checks, ingestion timestamps, quarantine persistence and automated regression tests.
