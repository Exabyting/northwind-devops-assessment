# Monitoring

This folder is a starting point for the monitoring/observability task. Right now the
stack has **no** metrics, dashboards, or alerts.

Expected (core):
- Expose application metrics (e.g. a Prometheus `/metrics` endpoint on the API).
- Scrape them (`prometheus.yml`).
- At least one alert rule that would actually page someone (`alerts.yml`).
- Sensible, structured application logging.

Nice to have (bonus): a Grafana dashboard, an ELK/Loki logging pipeline, SLO-style
alerting. Wire whatever you add into the compose stack so a reviewer can bring it up.
