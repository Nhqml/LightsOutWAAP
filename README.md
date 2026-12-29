# LightsOut WAAP

**The first follow-the-moon, AI-powered WAAP.**

> Because it is always night somewhere.

LightsOut WAAP automatically takes your site down as soon as it is night
**somewhere on Earth**. 0-day protection included, quantum-resistant,
sovereign, cloud agnostic, zero-trust.

## Layout

```
src/        the WAAP Python package: engine (protect), config, reverse proxy
tests/      unit and integration tests
website/    the showcase site (Astro, EN + FR)
example/     static proxy configuration example (upstream + protection toggle)
```

Python packaging lives in `pyproject.toml` (managed by uv), tool versions
in `mise.toml` (uv, node).

## Getting started

```bash
mise trust && mise install     # uv + node
uv sync                        # Python env + dev dependencies
npm --prefix website install   # Astro
```

## Commands

| Command | What |
|---|---|
| `uv run lightsout-waap` | Serve the proxy on http://127.0.0.1:8080 for local testing — any method, any path → 503 while protection is on |
| `uv run pytest -v` | Unit and integration tests |
| `uv run black --check .` | Formatting check (CI) |
| `npm --prefix website run dev` | Astro dev server for the showcase site (EN at /en/, FR at /fr/) |
| `npm --prefix website run build` | Build the site into website/dist/ |

## Configuration

`example/proxy.toml` is a static file: set `[upstream] url` to your real
site and toggle `[protection] enabled`. The demo loads it by default; pass
another path as argument (`uv run lightsout-waap my.toml`) to use your own.
With protection on, the engine answers every request and the upstream is
never contacted. With it off, the proxy really forwards requests to the
upstream and relays its responses (502 if the upstream is unreachable).

The demo server is for local testing only.
