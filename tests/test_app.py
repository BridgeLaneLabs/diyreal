"""The app starts, answers its health check and serves the home page.

TestClient talks to the app directly in Python (no Docker, no network), so these
run in about a second. The Docker build is still checked separately in CI.
"""
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_is_ok():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_home_page_loads():
    r = client.get("/")
    assert r.status_code == 200
    assert "text/html" in r.headers["content-type"]
    assert "<html" in r.text.lower()


def test_unknown_page_is_404():
    assert client.get("/no-such-page-here").status_code == 404


def test_green_screen_theme_is_loaded_and_served():
    # The shared Bridge Lane Labs look: site/bll-theme.css is a copy of the handbook's brand/theme.css.
    assert "/bll-theme.css" in client.get("/").text
    assert "--bll-phosphor" in client.get("/bll-theme.css").text
