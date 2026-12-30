# Installation and runtime prerequisites

## Current offline pattern

The bundled geocoder-response fixture is processed using the Python standard library. It does not require Pelias, Elasticsearch, Docker, regional extracts, credentials, or network access. Requirements: Python 3.11+ and Git.

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
python examples/pattern.py
python -m unittest discover -s tests -v
```

Windows PowerShell:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python examples/pattern.py
python -m unittest discover -s tests -v
```

## Optional Pelias geocoder

A live Pelias deployment requires a version-matched Pelias Docker Compose configuration, Elasticsearch, importer services, and authorized regional data sources (for example OSM and other open datasets). This repository does not include a pinned Compose stack, data extract, or verified import sequence.

Use the official [Pelias documentation](https://pelias.io/) and follow one release's complete deployment/import guide. Record exact image tags/digests, dataset licenses and checksums, import scope, disk requirements, service ports, and cleanup. Keep Elasticsearch and API endpoints private/loopback during development; do not expose unauthenticated services.

**Status: offline fixture is runnable; live Pelias installation and geocoding API are not implemented or validated.**
