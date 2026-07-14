"""
Northwind API — a small service for the DevOps assessment.

Deliberately minimal. A couple of things here are intentionally naive and are part
of the exercise (see the assessment brief); do not assume the current shape is the
intended final state.
"""
import os
import socket

from flask import Flask, jsonify

app = Flask(__name__)

# Required configuration. Read at import time: if this is missing or misnamed in the
# environment, the process exits on boot.
DATABASE_URL = os.environ["DATABASE_URL"]  # e.g. postgres://app:app@db:5432/app

# Optional. Should come from the environment / a secret, never be committed.
API_KEY = os.environ.get("API_KEY", "")

APP_VERSION = os.environ.get("APP_VERSION", "dev")


def _db_endpoint():
    """Pull host:port out of a postgres:// URL (crude, dependency-free)."""
    hostport = DATABASE_URL.split("@")[-1].split("/")[0]
    host, _, port = hostport.partition(":")
    return host, int(port or "5432")


def db_reachable(timeout=1.0):
    try:
        host, port = _db_endpoint()
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except Exception:
        return False


@app.get("/")
def index():
    return jsonify(service="northwind-api", version=APP_VERSION)


@app.get("/health")
def health():
    """Readiness: healthy only once the database is reachable."""
    if db_reachable():
        return jsonify(status="ok"), 200
    return jsonify(status="degraded", reason="database unreachable"), 503


# NOTE: there is no /metrics endpoint yet — see the monitoring task.

if __name__ == "__main__":
    # Development server. Fine for local hacking; not what you'd run in production.
    app.run(host="0.0.0.0", port=8000)
