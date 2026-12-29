"""Static configuration loading for the LightsOut WAAP proxy."""

import tomllib
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Config:
    """The proxy configuration, loaded from a static TOML file."""

    listen_host: str = "127.0.0.1"
    listen_port: int = 8080
    upstream_url: str = "http://127.0.0.1:9000"
    protection_enabled: bool = True


def load_config(path: str | Path = "example/proxy.toml") -> Config:
    """Load the proxy configuration from a TOML file.

    A missing file or missing keys fall back to the defaults: protection on,
    upstream on port 9000, listen on 127.0.0.1:8080.
    """
    path = Path(path)
    if not path.exists():
        return Config()
    with path.open("rb") as handle:
        data = tomllib.load(handle)
    listen = data.get("listen", {})
    upstream = data.get("upstream", {})
    protection = data.get("protection", {})
    return Config(
        listen_host=listen.get("host", "127.0.0.1"),
        listen_port=listen.get("port", 8080),
        upstream_url=upstream.get("url", "http://127.0.0.1:9000"),
        protection_enabled=protection.get("enabled", True),
    )
