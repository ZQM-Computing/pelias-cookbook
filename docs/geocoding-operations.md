# Pelias geocoding operations: imports, queries, and quality checks

> **Evidence boundary.** This page is design guidance written from the
> upstream Pelias architecture. It is not runtime-validated in this
> repository: the only runnable pattern here is the offline
> geocoder-response fixture in `examples/pattern.py`, which needs no Pelias
> services, Elasticsearch, Docker, or network. Verify service names, image
> tags, and configuration keys against the Pelias release you pin before
> importing real data.

## What Pelias actually is

Pelias is not one program but a set of cooperating services in front of an
Elasticsearch index. The API service answers geocoding queries. Supporting
services parse addresses into components (the libpostal-backed parser),
resolve points to administrative areas (the point-in-polygon service), and
look up place hierarchies for display labels. Importer services load source
data into Elasticsearch: OpenStreetMap extracts, Who's On First gazetteer
data, OpenAddresses address points, and street interpolation data derived
from OpenStreetMap polylines. A working deployment is therefore mostly an
exercise in data operations: choosing sources for your region, importing
them in a sane order, and proving the index answers the queries your users
actually type.

Configuration lives in a single `pelias.json` file that every service reads:
Elasticsearch connection details, which importers run, source file paths,
and API behaviour such as default focus point and result layers. Keep that
file in version control, treat changes to it as deployments, and record the
exact image tags or digests of every service beside it. Pelias components
version together in practice; mixing a new API image with an old importer
against an index built by a third version is a reliable source of subtle
field mismatches.

## Import workflow

Build the index in a deliberate sequence. Create the Elasticsearch index
first with the schema tooling from the same release, then run importers from
the most authoritative, slowest-changing data to the most volatile: Who's On
First for administrative geography, OpenStreetMap for venues and streets,
OpenAddresses for address points where coverage exists, and interpolation
data so addresses between known points can still resolve along a street.
Each importer is a batch job that can take minutes to hours depending on
region size; run them one at a time on a first build, watch document counts
per source and layer, and keep the logs. A partial import that exits cleanly
is worse than a loud failure, because the geocoder will happily answer with
whatever subset landed.

Disk and memory planning matters more than CPU. Elasticsearch needs heap
sized to the index and the host, plus disk headroom for merges during
import; running the index on the same small volume as the source extracts
invites a full-disk failure mid-import. Decide your update cadence up front:
rebuilding the whole index from fresh extracts on a schedule is simpler and
more predictable than incremental updates, and it gives you a natural
rollback point if you build into a new index and swap an alias when the new
build passes checks.

Licensing follows the sources. OpenStreetMap data carries Open Database
License obligations, OpenAddresses aggregates many local sources with their
own terms, and Who's On First has its own licensing. Record source, vintage,
and license for every import so results can be attributed correctly.

## Querying and reading results

The API exposes forward search, autocomplete, reverse geocoding, and a
place lookup by identifier. Responses are GeoJSON feature collections; each
feature carries a label, layer (such as `address`, `venue`, `street`, or
`locality`), source, confidence, and match type. The offline fixture in
this repository flattens the top feature into label, confidence, longitude,
and latitude, which is the minimum a client should extract — but production
clients should also keep the layer and match type, because a confident
locality match and a confident address match are very different answers to
the same query string.

Shape queries rather than accepting defaults. A `focus.point` biases ranking
toward a map centre, `boundary.country` and rectangular or circular
boundaries constrain results, and the `layers` parameter prevents a venue
from outranking the address the user typed. Autocomplete is a different
endpoint with prefix behaviour, not a faster search; wiring a typeahead box
to full search gives worse ranking and heavier load. For reverse geocoding,
the requested layers decide whether you get the nearest address, street, or
administrative area, and sparse rural data often means the honest answer is
a locality kilometres away — surface that distance instead of implying
precision.

## Validation and failure modes

Maintain a golden query set for your region: a known address, a venue, an
intersection, an ambiguous place name that focus should disambiguate, a
misspelling, and a reverse lookup at a known coordinate. Run it after every
import, configuration change, or component upgrade, and diff the top result
for each query. Track index document counts by source and layer between
builds; a count that drops sharply usually means an importer read a
truncated extract or a changed source schema, not that the world shrank.

Common failures are Elasticsearch heap pressure during import, version skew
between components, address parsing surprises from libpostal on unusual
formats, and duplicate or conflicting records when OpenStreetMap and
OpenAddresses both supply the same address with different coordinates.
None of these announce themselves in the API; they show up as ranking
complaints, which is why the golden set matters.

## Security posture

Elasticsearch and the supporting services have no business being reachable
from untrusted networks: bind them to loopback or a private network, and
expose only the API through a reverse proxy that adds TLS, rate limiting,
and, if needed, API keys. Geocoding queries are location data, so keep
query logs short-lived and access-controlled. Run importers with read-only
access to source data, keep credentials for any licensed source out of the
repository and out of `pelias.json` copies you share, and treat the index
itself as derived data that can be rebuilt from recorded sources rather
than as a system of record.
