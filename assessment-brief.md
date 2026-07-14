# DevOps Engineer — Assessment Brief

Thanks for taking the time. This is a small, realistic slice of infrastructure work on a
service that needs tightening up. We care less about polish and more about how you
harden, automate, diagnose, and document — the way you would owning infrastructure for a
real team.

- **Effort:** aim for ~5–6 focused hours.
- **Deadline:** within **5 calendar days** of receiving the repo link.
- **Runs locally:** everything works with Docker + Terraform on your machine. **No cloud
  account or spend is required.** Cloud-specific work is optional (bonus) — we'll go
  deeper on your cloud experience in conversation.

---

## The scenario

You've taken over infrastructure for **Northwind**, a small containerized service (a
Flask API backed by Postgres). It works in principle, but it was set up in a hurry:

- The **UAT api container is restarting over and over** after a recent config change.
- The **container image** is built in a way you wouldn't ship.
- The **Terraform** for the environment is incomplete and won't `plan` cleanly.
- The **CI pipeline** is brittle and unsafe.
- There's **no monitoring** — nobody would know if it went down.
- Secrets are sitting in plain sight.

Your job is to make it production-shaped: reproducible, observable, safe to deploy, and
documented well enough for an on-call teammate.

---

## Ground rules

1. **Estimate first.** Fill in `ESTIMATE.md` and commit it as your **first commit**. This
   is graded — we want accuracy and honesty, not the lowest number.
2. **Security-first.** No secrets in the repo. Use `.env` / `*.tfvars` (both gitignored)
   from the provided `*.example` files. Close things that shouldn't be open.
3. **Reproducible.** A reviewer runs everything from a clean checkout. Anything needed to
   run must come from committed code + example files — **no `.env`, no `*.tfstate`, no DB
   dumps** (all gitignored).
4. **Keep it proportionate.** This is part-time, project-based work. Prefer clear,
   maintainable solutions over gold-plating.
5. **Time box.** If a task runs long, ship what works, and note it. We're evaluating
   judgment, not endurance.

---

## Tasks

### Task 1 — Containerize & harden

Improve `app/Dockerfile` and `docker-compose.yml` to production standards.

- Rework the image: pin the base, use layer caching (deps separate from source), add a
  `.dockerignore`, run as a **non-root** user, add a `HEALTHCHECK`, run a real server
  (not the Flask dev server), and shrink the image.
- Remove any **baked-in / committed secrets**; source them from the environment.
- Harden compose: restart policy, healthchecks, **don't expose the database** to the
  host, add resource limits, and give the database a persistent volume.

### Task 2 — Infrastructure as Code

Make `infra/` a clean, reproducible definition of the environment (`terraform apply`
should bring up a hardened stack).

- `terraform plan` currently **fails** — fix it.
- Remove **hardcoded secrets**; drive them through variables (with a
  `terraform.tfvars.example`, real values gitignored).
- Fix anything **over-exposed** to the network.
- Add useful **outputs**, and document (in comments or the runbook) how you'd manage
  **remote state** for a real team.

### Task 3 — CI/CD pipeline

Fix `.github/workflows/ci.yml` so it's safe and useful.

- **Deploy must not run if tests fail.**
- Stop **leaking secrets** in logs; handle credentials properly.
- Add dependency/build **caching**, and pin/upgrade the actions used.
- Tag images by **commit SHA** (not just `latest`), and describe a **rollback** and a
  low-downtime deploy approach (a documented/scripted rollback is fine — you don't need a
  live cloud target).
- Scope the **triggers** sensibly.

### Task 4 — Incident: UAT API is restarting repeatedly

The UAT api container crash-loops. Reproduce it, find the **root cause**, and fix it.

- Diagnose from container logs/state (`docker compose logs api`, `docker compose ps`).
- Fix the root cause **and** any related fragility that let a small change take the
  service down.
- Fill in the **incident section of `docs/RUNBOOK.md`** and the incident report in your
  PR: symptom, diagnosis, root cause, fix, prevention.

### Task 5 — Monitoring, logging & alerting

Make the service observable (`monitoring/` has stubs).

- Expose application **metrics** (e.g. a Prometheus `/metrics` endpoint on the API).
- **Scrape** them (`prometheus.yml`) and wire the monitoring into the compose stack so a
  reviewer can bring it up.
- Add at least **one meaningful alert** (e.g. API down / failing health, or elevated
  error rate) in `alerts.yml`.
- Improve application **logging** (structured, sensible levels).

### Bonus tasks (optional)

Tie-breakers, not requirements — don't sacrifice the core tasks.

- **Kubernetes:** manifests or a small Helm chart for the service.
- **Observability depth:** a Grafana dashboard, or a Loki/ELK logging pipeline.
- **DB backup & recovery:** a scripted backup + a **tested** restore, documented.
- **Secrets management:** SOPS/Vault/age or similar instead of plain env.
- **Cloud IaC:** an AWS/Azure/GCP Terraform module that `validate`s / `plan`s cleanly
  (no apply needed) to show cloud-specific experience.

---

## Submission workflow

The repository link will be shared with you. Follow this exactly — the workflow is part
of what we evaluate.

1. **Fork** the repository to your own account.
2. **One working branch** off `main`: `submission/<firstname-lastname>`.
3. **Commit your estimate first** (`estimate: effort breakdown`).
4. **One commit per task**, in order, `<scope>: <summary>` — see the table in `README.md`.
5. Open a **PR from your fork's branch into the original repo's `main`**.
6. Put your write-up (incident report, security notes, verify steps, actual vs estimated
   hours) in the **PR description** (template pre-filled).

### Conventions

- **Branch:** `submission/<firstname-lastname>` (e.g. `submission/jane-doe`).
- **Commits:** one per task — `estimate:`, `task-1:` … `task-5:`, optional `bonus:`.
- **PR title:** `[Submission] <Full Name> — DevOps Engineer Assessment`, opened from
  `your-fork:submission/<name>` into `original-repo:main`.

---

## What we look for

- **Security-first instincts:** secrets out of the repo, nothing needlessly exposed,
  least privilege.
- **Docker done right:** small, non-root, healthchecked, reproducible images.
- **Reproducible IaC** that actually applies, with no hardcoded secrets.
- **A safe pipeline:** tests gate deploys, no secret leakage, sane caching, real
  versioning and rollback.
- **Real troubleshooting:** root cause found from logs, not guessed or masked.
- **Observability** that would actually catch an outage.
- **Documentation an on-call teammate could follow** at 2am.
- **Estimation accuracy**, deadline, and clear communication. If you hit a blocker or need
  to revise your timeline, tell us **before** the deadline — that's exactly what we value.

Good luck.
