# Pelias Cookbook

<!-- ZQM-START -->
<!-- markdownlint-disable MD033 -->
<p align="center">
  <strong>ZQM Computing — Geospatial Engineering & Scientific Computing</strong><br>
  <a href="https://github.com/ZQM-Computing">ZQM Computing</a>
</p>
<!-- markdownlint-enable MD033 -->
<!-- ZQM-END -->

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

A **Pelias cookbook** — open geocoding from OpenStreetMap and open data. Not yet started in the Docker remainder on Node-1 and Node-3 (API port 4000, pip port 14200, Elasticsearch localhost-only). Patterns are planned from the design, not yet from verified runs. It is intended for Developers who run their own geocoder instead of a hosted API. Validate each pattern against your own data, software versions, and operating environment before adopting it.

## Repository role and status

**Status:** Active, public — first pattern pass landed. The offline pattern below is runnable; live-tool passes remain planned.

**What this repository is:** Pelias patterns — see the table below.

**What it contributes:** Part of the ZQM Computing geospatial portfolio. The umbrella index for the series is [geospatial-cookbooks](https://github.com/ZQM-Computing/geospatial-cookbooks).

**Standing:** This repository is maintained independently. Automated checks cover only the paths and environments configured in its workflows; they do not establish production readiness or operational certification.

## Who this is for

Developers who run their own geocoder instead of a hosted API.

## Prerequisites

None of the items below are required for the offline pattern; they apply to live-tool passes.

- Pelias via Docker Compose
- An OSM extract and open-data imports for your region
- Elasticsearch for the index pass

## Patterns

One offline pattern is runnable now. It uses bundled fixture data; no credentials, network calls, or upstream binaries are required.

| # | Example | What it demonstrates | Status |
|---|---------|----------------------|--------|
| 01 | `examples/pattern.py` | Flatten the top Pelias geocoder feature into a coordinate record. | Runnable offline with bundled fixture |
| 02+ | planned live-tool passes | Documented in the original roadmap notes | Not written |

## Repository layout

```text
pelias-cookbook/
├── examples/          # runnable offline pattern
├── tests/             # stdlib unittest checks
├── README.md
└── LICENSE
```

## Verification

Run from the repository root:

```bash
python examples/pattern.py
python -m unittest discover -s tests
```

The pattern contains original MIT code only; the upstream tool keeps its own license and is not bundled here.

## Contributing

A contributing guide lands with the first pattern pass. Report security issues to <zqmcomputing@gmail.com> — please do not open a public issue for those.

## More from this series

- [elasticsearch-cookbook](https://github.com/ZQM-Computing/elasticsearch-cookbook) — Single-node indices, mappings, and geo search
- [osmnx-cookbook](https://github.com/ZQM-Computing/osmnx-cookbook) — Street networks, routing, and OpenStreetMap graphs in Python
- [geoserver-cookbook](https://github.com/ZQM-Computing/geoserver-cookbook) — Publishing, styling, federation, and securing OGC services
