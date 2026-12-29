"""Minimal reverse proxy exposing the LightsOut WAAP engine."""

import http.client
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit

from lightsout_waap.config import Config, load_config
from lightsout_waap.engine import protect


class LightsOutHandler(BaseHTTPRequestHandler):
    """Reverse-proxy every request: engine first, upstream if allowed."""

    def __getattr__(self, name: str):
        """Route every HTTP method to the engine, whatever its name.

        BaseHTTPRequestHandler dispatches to ``do_<METHOD>``; this catch-all
        answers any method, known or invented, with the engine's verdict.
        """
        if name.startswith("do_"):
            return self._handle
        raise AttributeError(name)

    def send_response(self, code, message=None):
        """Send the status line without the default Server header."""
        self.log_request(code)
        self.send_response_only(code, message)
        self.send_header("Date", self.date_time_string())

    def _handle(self) -> None:
        config = self.server.config
        if config.protection_enabled:
            # The engine answers; the upstream is never contacted.
            response = protect(self)
            self._respond(response.status, response.body, "text/plain; charset=utf-8")
            return
        self._forward(config.upstream_url)

    def _respond(self, status: int, body: bytes, content_type: str) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-LightsOut-Protection", "active")
        self.send_header("X-Follow-The-Moon", "engaged")
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def _forward(self, upstream_url: str) -> None:
        """Forward the request to the upstream and relay its response.

        http only, no header rewriting: keep it simple.
        """
        upstream = urlsplit(upstream_url)
        connection = http.client.HTTPConnection(
            upstream.hostname, upstream.port or 80, timeout=10
        )
        try:
            length = int(self.headers.get("Content-Length", 0) or 0)
            body = self.rfile.read(length) if length else None
            connection.request(self.command, self.path, body=body)
            upstream_response = connection.getresponse()
            data = upstream_response.read()
            self.send_response(upstream_response.status)
            self.send_header(
                "Content-Type",
                upstream_response.getheader("Content-Type")
                or "text/plain; charset=utf-8",
            )
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            if self.command != "HEAD":
                self.wfile.write(data)
        except OSError:
            self._respond(
                502,
                b"LightsOut WAAP: upstream unreachable.\n",
                "text/plain; charset=utf-8",
            )
        finally:
            connection.close()

    def log_message(self, fmt: str, *args: object) -> None:
        """Disable request logging. The WAAP sleeps."""


class ProxyServer(ThreadingHTTPServer):
    """HTTP server carrying the static proxy configuration."""

    def __init__(self, address, config: Config):
        super().__init__(address, LightsOutHandler)
        self.config = config


def serve(config: Config) -> None:
    """Serve the proxy until interrupted."""
    server = ProxyServer((config.listen_host, config.listen_port), config)
    if config.protection_enabled:
        mode = "protection ON: the engine answers, the upstream is never contacted"
    else:
        mode = f"protection OFF: forwarding to {config.upstream_url}"
    print(
        f"LightsOut WAAP proxy listening on http://{config.listen_host}:{config.listen_port}"
    )
    print(f"  {mode}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


def main() -> None:
    """Console script entry point: load the static config and serve.

    Usage: lightsout-waap [config.toml] — defaults to example/proxy.toml.
    """
    path = sys.argv[1] if len(sys.argv) > 1 else "example/proxy.toml"
    serve(load_config(path))
