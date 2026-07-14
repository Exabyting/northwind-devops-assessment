# Northwind — DevOps Starter Environment

A small containerized service with several rough edges: an unhardened image, an
incomplete Terraform config, a brittle CI pipeline, no monitoring, and a UAT
environment that's currently misbehaving. Your job is to make it production-shaped.

- **Read [`assessment-brief.md`](assessment-brief.md) first** — tasks, ground rules, and
  how you'll be evaluated.
- **[`ESTIMATE.md`](ESTIMATE.md)** — fill it in and commit it **before** any other work.
- This runs **entirely locally with Docker** — no cloud account or spend required.

## Requirements

- Docker + Docker Compose
- Terraform ≥ 1.5 (for the IaC task)
- Internet access on first run (base images / provider plugins are pulled)

## The stack

```
app/                 Flask service + tests + Dockerfile
docker-compose.yml   local / UAT stack
infra/               Terraform (Docker provider — applies locally, free)
monitoring/          Prometheus/alert stubs to complete
docs/RUNBOOK.md      runbook to fill in
.github/workflows/   CI pipeline
.env.example         copy to .env (gitignored) for local secrets
```

## Bring it up

```bash
docker compose up -d --build
docker compose ps
docker compose logs -f api
```

> Heads up: as shipped, the UAT stack is **not healthy** — that's one of the tasks.
> `curl localhost:8000/health` and the api logs are your friends.

Terraform environment (after the IaC task):

```bash
cd infra
terraform init
terraform plan     # currently fails as-is — see the IaC task
```

## Submission workflow (please follow exactly)

The repo link is shared with you; the workflow is part of what we evaluate.

1. **Fork** this repository to your own account.
2. **Create one branch** off `main` in your fork:
   `submission/<firstname-lastname>` (lowercase, hyphenated).
3. **Commit your estimate first**: `estimate: effort breakdown`.
4. **One commit per task**, in order, using `<scope>: <summary>`:

   | Order | Commit message |
   |---|---|
   | 1 | `estimate: effort breakdown` |
   | 2 | `task-1: containerize and harden the service` |
   | 3 | `task-2: reproducible infrastructure as code` |
   | 4 | `task-3: ci/cd pipeline with gated deploy and rollback` |
   | 5 | `task-4: diagnose and fix the uat incident` |
   | 6 | `task-5: monitoring, logging and alerting` |
   | 7 (optional) | `bonus: <short description>` |

   Scope must be one of: `estimate`, `task-1` … `task-5`, `bonus`. Keep each task in its
   own commit.
5. Open a **Pull Request from your fork's branch into the original repo's `main`**,
   titled: `[Submission] <Full Name> — DevOps Engineer Assessment`.
6. Put your write-up (incident report, security notes, verify steps, actual vs estimated
   hours) in the **PR description** — a template is pre-filled.

> **Code only — no secrets, no state, no DB dumps.** Never commit `.env`, `*.tfvars`,
> `*.tfstate`, or a database export (all gitignored). Anything needed to run must come
> from committed code + `*.example` files a reviewer copies. Reviewers run everything
> from a clean checkout.

## Reset

```bash
docker compose down -v
cd infra && terraform destroy   # if you applied it
```

Good luck — build it the way you'd hand it to an on-call team.
