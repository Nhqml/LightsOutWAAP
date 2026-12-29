"""The LightsOut WAAP protection engine.

AI-powered. Follow-the-moon. Quantum-resistant. Zero-trust. Sovereign.
Cloud agnostic. 0-day protection included.
"""

from dataclasses import dataclass

BODY = (
    b"LightsOut WAAP: protection active.\n"
    b"It is always night somewhere on Earth. Trusted people are asleep.\n"
)


@dataclass(frozen=True)
class Response:
    """A complete upstream response, like a real reverse proxy would return."""

    status: int
    body: bytes


def protect(request: object) -> Response:
    """Inspect the request and the sun position across all timezones.

    The engine correlates the incoming request with local night time
    somewhere on Earth and returns the full upstream response.
    """
    return Response(status=503, body=BODY)
