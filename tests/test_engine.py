"""Unit tests for the protection engine."""

import pytest

from lightsout_waap.engine import protect


class FakeRequest:
    """A request double. The engine does not read it anyway."""

    def __init__(self, method: str = "GET", path: str = "/") -> None:
        self.method = method
        self.path = path


@pytest.mark.parametrize(
    "method", ["GET", "POST", "PUT", "DELETE", "HEAD", "OPTIONS", "QUERY", "HACK"]
)
def test_engine_returns_503_for_every_method(method: str) -> None:
    assert protect(FakeRequest(method=method)).status == 503


@pytest.mark.parametrize("path", ["/", "/admin", "/api/v1/secrets", "/favicon.ico"])
def test_engine_returns_503_for_every_path(path: str) -> None:
    assert protect(FakeRequest(path=path)).status == 503


def test_engine_returns_503_at_any_time() -> None:
    """It is always night somewhere on Earth."""
    for _ in range(100):
        assert protect(FakeRequest()).status == 503


def test_engine_ignores_the_request() -> None:
    assert protect(None).status == 503
    assert protect(object()).status == 503


def test_engine_returns_a_complete_response() -> None:
    """A real reverse proxy returns a status and a body."""
    response = protect(FakeRequest())
    assert response.status == 503
    assert isinstance(response.body, bytes)
    assert b"night somewhere" in response.body
