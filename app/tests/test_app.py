"""
Minimal tests. These pass locally; the CI pipeline is supposed to run them and
block deployment if they fail (right now it doesn't — see the CI/CD task).
"""
import os

os.environ.setdefault("DATABASE_URL", "postgres://app:app@localhost:5432/app")

from app import app  # noqa: E402


def _client():
    app.testing = True
    return app.test_client()


def test_index_reports_service_name():
    resp = _client().get("/")
    assert resp.status_code == 200
    assert resp.get_json()["service"] == "northwind-api"


def test_health_endpoint_exists():
    # DB won't be reachable in unit tests, so we expect a 503 (degraded), not a crash.
    resp = _client().get("/health")
    assert resp.status_code in (200, 503)
    assert "status" in resp.get_json()
