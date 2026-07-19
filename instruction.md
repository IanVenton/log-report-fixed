There is an access log at `/app/access.log`. Parse it and write a JSON summary
report to `/app/report.json` containing exactly these three fields:

1. `total_requests` (integer) — the total number of log lines in the file.
2. `unique_ips` (integer) — the number of distinct client IP addresses seen.
3. `top_path` (string, e.g. `/index.html`) — the request path that appears most
   often across all requests (GET, POST, or otherwise).

The task is complete once `/app/report.json` exists and all three fields match
the correct values computed from the log.
