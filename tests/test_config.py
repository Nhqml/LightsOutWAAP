"""Unit tests for the static proxy configuration."""

from pathlib import Path

from lightsout_waap.config import load_config


def test_defaults_when_file_is_missing(tmp_path) -> None:
    config = load_config(tmp_path / "nope.toml")
    assert config.protection_enabled is True
    assert config.listen_host == "127.0.0.1"
    assert config.listen_port == 8080
    assert config.upstream_url == "http://127.0.0.1:9000"


def test_loads_a_static_toml_file(tmp_path) -> None:
    path = tmp_path / "proxy.toml"
    path.write_text(
        '[listen]\nhost = "0.0.0.0"\nport = 9090\n\n'
        '[upstream]\nurl = "http://example.com:8080"\n\n'
        "[protection]\nenabled = false\n",
        encoding="utf-8",
    )
    config = load_config(path)
    assert config.listen_host == "0.0.0.0"
    assert config.listen_port == 9090
    assert config.upstream_url == "http://example.com:8080"
    assert config.protection_enabled is False


def test_partial_file_keeps_defaults(tmp_path) -> None:
    path = tmp_path / "proxy.toml"
    path.write_text("[protection]\nenabled = false\n", encoding="utf-8")
    config = load_config(path)
    assert config.protection_enabled is False
    assert config.listen_port == 8080
    assert config.upstream_url == "http://127.0.0.1:9000"


def test_shipped_example_config_loads() -> None:
    """The example/proxy.toml shipped with the project must stay valid."""
    path = Path(__file__).parent.parent / "example" / "proxy.toml"
    config = load_config(path)
    assert config.protection_enabled is True
    assert config.listen_host == "127.0.0.1"
    assert config.listen_port == 8080
