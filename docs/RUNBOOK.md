# Northwind Runbook

A runbook a teammate could follow at 2am. Fill in the sections as you complete the
tasks — the incident section is a required deliverable for the incident task.

## Environments

| Env | How to bring it up | URL |
|---|---|---|
| Local / UAT | `docker compose up -d` | http://localhost:8000 |
| IaC (UAT-like) | `cd infra && terraform apply` | http://localhost:18080 |

## Deploy & rollback

<How a release goes out, and exactly how to roll back to the previous version.>

## Incident: "UAT API is restarting repeatedly"

- **Symptoms:** <what an operator sees>
- **How to diagnose:** <commands, where to look>
- **Root cause:** <fill in>
- **Fix:** <fill in>
- **Prevention:** <fill in>

## Backup & recovery

<How database backup/restore works, if implemented.>

## Common operations

<Restart a service, tail logs, check health, etc.>
