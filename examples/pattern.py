#!/usr/bin/env python3
"""Flatten the top Pelias geocoder feature into a coordinate record.

Offline pattern from the ZQM Computing cookbook series. Uses bundled sample
data only: no credentials, network calls, or upstream tool binaries.
"""
from __future__ import annotations

import json
import math
import re
from typing import Any

SAMPLE: Any = {"features":[{"properties":{"label":"Example City, US","confidence":0.9},"geometry":{"coordinates":[-81.3,28.5]}}]}


def pattern(data: Any) -> dict:
    """Return a flat, JSON-serializable record from the sample input."""
    feature = data["features"][0]
    properties = feature["properties"]
    longitude, latitude = feature["geometry"]["coordinates"]
    return {"label": properties.get("label", ""), "confidence": properties.get("confidence", 0.0), "lon": longitude, "lat": latitude}


if __name__ == "__main__":
    print(json.dumps(pattern(SAMPLE), indent=2, sort_keys=True))
