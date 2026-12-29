"""Integration tests: boot the real proxy and hit it over HTTP."""

import http.client
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

from lightsout_waap.config import Config
from lightsout_waap.server import ProxyServer

METHODS = [
    "GET",
    "POST",
    "PUT",
    "DELETE",
    "HEAD",
    "OPTIONS",
    "QUERY",
    "HACK",
    "M-SEARCH",
]


class UpstreamHandler(BaseHTTPRequestHandler):
    """A fake upstream site that counts the requests it receives."""

    hits = 0
    last_path = None

    def do_GET(self) -> None:
        type(self).hits += 1
        type(self).last_path = self.path
        body = b"hello from upstream\n"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args) -> None:
        pass


def start(server):
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return thread


def stop(server, thread) -> None:
    server.shutdown()
    server.server_close()
    thread.join(timeout=5)


@pytest.fixture()
def upstream():
    UpstreamHandler.hits = 0
    UpstreamHandler.last_path = None
    server = ThreadingHTTPServer(("127.0.0.1", 0), UpstreamHandler)
    thread = start(server)
    yield server
    stop(server, thread)


def make_proxy(config: Config):
    server = ProxyServer(("127.0.0.1", 0), config)
    return server, start(server)


@pytest.fixture()
def protected_proxy(upstream):
    host, port = upstream.server_address
    config = Config(upstream_url=f"http://{host}:{port}", protection_enabled=True)
    server, thread = make_proxy(config)
    yield server
    stop(server, thread)


@pytest.fixture()
def open_proxy(upstream):
    host, port = upstream.server_address
    config = Config(upstream_url=f"http://{host}:{port}", protection_enabled=False)
    server, thread = make_proxy(config)
    yield server
    stop(server, thread)


def fetch(server, method: str, path: str):
    """Perform a real HTTP request against the running proxy."""
    host, port = server.server_address
    connection = http.client.HTTPConnection(host, port, timeout=5)
    connection.request(method, path)
    response = connection.getresponse()
    body = response.read()
    headers = {key.lower(): value for key, value in response.getheaders()}
    connection.close()
    return response.status, headers, body


def test_every_route_returns_503(protected_proxy) -> None:
    for path in ["/", "/admin", "/api/v1/secrets", "/health"]:
        status, _, _ = fetch(protected_proxy, "GET", path)
        assert status == 503, path


def test_every_method_returns_503(protected_proxy) -> None:
    for method in METHODS:
        status, _, _ = fetch(protected_proxy, method, "/")
        assert status == 503, method


def test_protection_headers_are_present(protected_proxy) -> None:
    status, headers, body = fetch(protected_proxy, "GET", "/")
    assert status == 503
    assert headers["x-lightsout-protection"] == "active"
    assert headers["x-follow-the-moon"] == "engaged"
    assert "server" not in headers
    assert headers["content-length"] == str(len(body))
    assert b"night somewhere" in body


def test_server_survives_a_burst_of_requests(protected_proxy) -> None:
    """The WAAP does not rate limit. It does not need to."""
    for _ in range(50):
        status, _, _ = fetch(protected_proxy, "GET", "/")
        assert status == 503


def test_protection_never_contacts_the_upstream(protected_proxy, upstream) -> None:
    fetch(protected_proxy, "GET", "/")
    fetch(protected_proxy, "POST", "/admin")
    assert UpstreamHandler.hits == 0


def test_forwarding_relays_the_upstream_response(open_proxy, upstream) -> None:
    status, _, body = fetch(open_proxy, "GET", "/index.html")
    assert status == 200
    assert body == b"hello from upstream\n"
    assert UpstreamHandler.hits == 1
    assert UpstreamHandler.last_path == "/index.html"


def test_forwarding_relays_the_upstream_status(open_proxy) -> None:
    # The fake upstream only implements GET: POST gets its 501, relayed as-is.
    status, _, _ = fetch(open_proxy, "POST", "/")
    assert status == 501


def test_upstream_unreachable_returns_502() -> None:
    config = Config(upstream_url="http://127.0.0.1:1", protection_enabled=False)
    server, thread = make_proxy(config)
    try:
        status, _, body = fetch(server, "GET", "/")
        assert status == 502
        assert b"upstream" in body
    finally:
        stop(server, thread)
