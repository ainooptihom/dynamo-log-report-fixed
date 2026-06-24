You have an Apache-style access log at /app/access.log. Parse it and write a JSON report to /app/report.json.

Success criteria:
1. The file /app/report.json exists and is valid JSON.
2. report.json contains "total_requests" as a positive integer count of all log lines.
3. report.json contains "unique_ips" as a positive integer count of distinct client IPs.
4. report.json contains "top_path" as a string of the most frequently requested URL path.
