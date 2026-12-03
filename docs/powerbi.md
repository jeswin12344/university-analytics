# Optional Power BI build
Import data/services.csv and outputs/requests_clean.csv. Set request_date to Date and service_id to whole number; create a one-to-many relationship from services to requests_clean. Example DAX measures:

```dax
Requests = COUNTROWS(requests_clean)
Closed Requests = CALCULATE([Requests], requests_clean[status] = "Closed")
Closure Rate = DIVIDE([Closed Requests], [Requests])
Average Resolution = CALCULATE(AVERAGE(requests_clean[resolution_hours]), requests_clean[status] = "Closed")
```
Use cards, monthly demand chart, service slicer, and service KPI table. Import outputs/quality_issues.csv separately for quality counts. These are implementation instructions, not a completed Power BI report.
