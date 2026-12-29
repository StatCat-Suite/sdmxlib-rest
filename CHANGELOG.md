# Changelog

All notable changes to this project are documented here. git-cliff drafts each
release's entry from the commit log, grouped under its own names (Breaking
Changes, Features, Bug Fixes and so on), and the release PR edits it. Releases
0.1.0 to 0.7.0 use Keep a Changelog's names (Breaking, Added, Changed, Fixed).

The project follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html);
before 1.0, a minor release may break.

## [0.17.0] - 2026-12-29

### Breaking Changes

- **deps**: Adopt sdmxlib 0.108.0 (GH-134)
  - Requires `sdmxlib>=0.108.0,<0.109`. Upgrade sdmxlib to 0.108.x in the same environment; sdmxlib 0.107.x, which 0.16.0 allowed, no longer satisfies the requirement.
  - sdmxlib 0.108 keeps store schema 2.55, canonical form 2, the manifest format and the Inventory format. An edition sealed with sdmxlib 0.100.1 or later opens unchanged.
  - sdmxlib 0.108 has no breaking change. It changes `FmrRegistry.submit` and `sdmxlib.migration`, which sdmxlib-rest does not call; a consumer that calls them follows sdmxlib's changelog.

## [0.16.0] - 2026-12-29

### Breaking Changes

- **deps**: Adopt sdmxlib 0.107.0 (GH-130)
  - Requires `sdmxlib>=0.107.0,<0.108`. Upgrade sdmxlib to 0.107.x in the same environment; sdmxlib 0.106.x, which 0.15.0 allowed, no longer satisfies the requirement.
  - sdmxlib 0.107 keeps store schema 2.55, canonical form 2, the manifest format and the Inventory format. An edition sealed with sdmxlib 0.100.1 or later opens unchanged.
  - sdmxlib 0.107 breaks `sdmxlib.migration`: `plan(..., held=)` on `Target.fmr` asks a new question, `fmr.held-version`, and `Plan.apply` raises until it is answered. sdmxlib-rest does not call it; a consumer that does follows sdmxlib's changelog.

### Testing

- State the bare-app HEAD premise by FastAPI version. FastAPI 0.170.0 answers HEAD on a GET-only route with 200; `HeadMethodMiddleware` is unchanged, because FastAPI 0.133 to 0.169 answer 405 without it.

## [0.15.0] - 2026-12-24

### Breaking Changes

- **deps**: Adopt sdmxlib 0.106.0 (GH-127)
  - Requires `sdmxlib>=0.106.0,<0.107`. Upgrade sdmxlib to 0.106.x in the same environment; sdmxlib 0.105.x, which 0.14.0 allowed, no longer satisfies the requirement.
  - sdmxlib 0.106 keeps store schema 2.55, canonical form 2, the manifest format and the Inventory format. An edition sealed with sdmxlib 0.100.1 or later opens unchanged.
  - sdmxlib 0.106 breaks `sdmxlib.migration`: a plan for `Target.fmr` and `Applied.expected_for` count an agency as declared only when `held=` says so. sdmxlib-rest calls neither; a consumer that does follows sdmxlib's changelog.

## [0.14.0] - 2026-12-24

### Breaking Changes

- **deps**: Adopt sdmxlib 0.105.0 (GH-124)
  - Requires `sdmxlib>=0.105.0,<0.106`. Upgrade sdmxlib to 0.105.x in the same environment; sdmxlib 0.100.1 to 0.100.3, which 0.13.0 allowed, no longer satisfy the requirement.
  - sdmxlib 0.101 to 0.105 keep store schema 2.55, canonical form 2, the manifest format and the Inventory format. An edition sealed with sdmxlib 0.100.1 or later opens unchanged.
  - sdmxlib 0.102 to 0.104 break `sdmxlib.migration` and `FmrRegistry.submit`. sdmxlib-rest calls neither; a consumer that does follows sdmxlib's changelog.

### Miscellaneous

- **deps**: Raise pydoclint to 0.12
- **deps**: Raise pyrefly to 1.5.3
- **deps**: Raise ruff, mkdocs-material and the uv_build cap

## [0.13.0] - 2026-12-20

### Breaking Changes

- **deps**: Adopt sdmxlib 0.100.1 (store schema 2.55)
- **structure**: `references=` on a metadata structure now includes the codelist a metadata attribute takes from its concept's core representation (GH-116)

### Bug Fixes

- **deps**: Require starlette 1.11

### Miscellaneous

- Drop the media_type suppressions Starlette 1.11 made dead

## [0.12.0] - 2026-12-08

### Breaking Changes

- **deps**: Adopt sdmxlib 0.96 (store schema 2.54)
  - Requires `sdmxlib>=0.96,<0.97`. sdmxlib 0.96 moves the store schema from 2.52 to 2.54, adding MetadataConstraint and ReportingTaxonomy tables, and opens 2.54 only.
  - Seal every edition again with sdmxlib 0.96 before upgrading. `LocalRegistry.edition` raises `StoreSchemaError` for an edition sealed at 2.52 by sdmxlib 0.95 or earlier.
  - A code with no name in the requested language takes its label from another language its name holds, where it took its id. The SDMX-CSV `<dim>_label` columns change for such codes.

### Testing

- Write Inventory leaves at the store schema sdmxlib opens

## [0.11.2] - 2026-12-04

### Bug Fixes

- **deps**: Require duckdb 2.0.1
  - duckdb 2.0.1 fixes 2.0.0's hangs and crashes at interpreter exit, and drops the `nanobind: leaked N instances!` report a process printed at exit (duckdb/duckdb-python#784).

### Miscellaneous

- **deps**: Adopt sdmxlib 0.95
  - Requires `sdmxlib>=0.95,<0.96`. sdmxlib 0.90 to 0.95 add the migration package, `sl.diff`, `sl.rewrite` and FMR support, none of which sdmxlib-rest calls, and list no breaking change. The store schema stays 2.52, so an edition sealed with sdmxlib 0.89 still opens and a consumer changes nothing beyond the requirement.
- **deps**: Raise ruff to 0.17.6, upgrade pyrefly to 1.5 (GH-110), and run CI on `astral-sh/setup-uv` v10.4.2
  - `pyrefly.toml` turns off pyrefly 1.5's two new rules, `explicit-any-use` and `partially-unknown-type`, and states why. `pyarrow-stubs` joins the dev group.

### Refactoring

- Fix the partially-unknown types left in our own code (GH-110)
  - `MiddlewareSpec.cls` is typed `Callable[..., ASGIApp]`, the middleware factory Starlette's `add_middleware` takes, where it was a bare `type`. A middleware class still passes; the change is to the type only.

## [0.11.1] - 2026-12-04

### Bug Fixes

- **structure**: `references=children` / `descendants` / `all` walk a MetadataStructure, a Metadataflow and a DSD (GH-107)
  - A MetadataStructure's references are the concept schemes of its metadata attributes, nested ones included, and the codelists of coded attributes. Before, the MSD came back alone, so a client could not label its attributes: the .Stat Data Explorer's Information panel showed every section with a blank heading.
  - A Metadataflow's child is its MSD; `descendants` / `all` add the MSD's concept schemes and codelists.
  - A DSD's `children` are its codelists and concept schemes, as `descendants` already gave. Before, they were empty.
  - `detail` shapes these as it shapes every other reference: in full for `detail=full`, as stubs otherwise.

### Testing

- Ignore the `opentelemetry._logs` DeprecationWarning that fastapi's import raises under opentelemetry 1.46, which aborted collection under `filterwarnings = error`.

## [0.11.0] - 2026-11-18

### Breaking Changes

- Give the time dimension of /availability as a time range (GH-102)
  - The DSD's time dimension in the answer's cube region is a `timeRange` from the earliest period's start to the latest period's end, both inclusive and zoneless, where it was a list of periods. Before: `{"id": "TIME_PERIOD", "values": ["2020", "2021"]}`. After: `{"id": "TIME_PERIOD", "timeRange": {"startPeriod": {"period": "2020-01-01T00:00:00", "isInclusive": true}, "endPeriod": {"period": "2021-12-31T23:59:59", "isInclusive": true}}}`.
  - `mode=available`, `mode=exact` and the per-component answers all build the range with sdmxlib 0.89's `sl.period_range`. Under `mode=available` the range spans every period the flow holds, ignoring `startPeriod` and `endPeriod`.
  - The time dimension keeps its `values` when the flow has no DSD time dimension, holds no periods, or holds a period that cannot be read.
  - An `AvailabilityValues` seam's stored answers are served as stored. Re-bake them with `sdmxlib.builders.build_dataflow_constraint` or `build_component_availability` from sdmxlib 0.89 to give the time dimension as a range, as a scanned answer does.

### Bug Fixes

- Read ?lang= like Accept-Language and ignore an unusable value (GH-80)
  - `?lang=` takes a comma list with q-weights, as the `Accept-Language` header does, and overrides the header with the tags it keeps, in preference order. A value with no usable tag, such as `en_US`, `*` or `-`, is ignored and the request's own `Accept-Language` applies, so `?lang=` never answers 400.
- Normalise request language tags before they reach sdmxlib (GH-80)
  - Language tags from `?lang=` and `Accept-Language` are lowercased by `sdmxlib.normalize_tag`, which refuses a tag that is not well-formed by RFC 5646. A refused tag is dropped, where sdmxlib 0.88 and later would have raised and answered 500.

### Miscellaneous

- **deps**: Adopt sdmxlib 0.89
  - Requires `sdmxlib>=0.89,<0.90`. sdmxlib 0.89 adds `sl.period_range`, which GH-102 uses.

## [0.10.3] - 2026-11-11

### Miscellaneous

- **deps**: Adopt sdmxlib 0.88
  - Requires `sdmxlib>=0.88,<0.89`, so sdmxlib-rest installs beside a statcatlib that requires 0.88. sdmxlib 0.88 raises `ManifestError` when it decodes a manifest whose `files` paths are absolute or leave the edition. `LocalRegistry.edition` already raises `ManifestError` for a manifest it refuses, so a provider handles the new case as it handles the others.

## [0.10.2] - 2026-11-06

### Miscellaneous

- **deps**: Adopt sdmxlib 0.87
  - Requires `sdmxlib>=0.87,<0.88`, so sdmxlib-rest installs beside a statcatlib that requires 0.87. sdmxlib-rest does not call the Inventory reader. A provider that reads the Inventory with its own `Fetch` follows sdmxlib's upgrading entry, because sdmxlib 0.87 calls `Fetch` from worker threads.

## [0.10.1] - 2026-11-06

### Miscellaneous

- **deps**: Adopt sdmxlib 0.86
  - Requires `sdmxlib>=0.86,<0.87`, as statcatlib 0.15.0 does. sdmxlib 0.86 adds `references=False` to `check_edition` and `check_on_open` and exports `decode_manifest`. sdmxlib-rest calls none of them, so a consumer changes nothing beyond the requirement.

## [0.10.0] - 2026-11-04

### Features

- Report sdmxlib_version in GET / (GH-93)

### Miscellaneous

- **deps**: Adopt sdmxlib 0.85 (GH-93)

## [0.9.2] - 2026-11-03

### Documentation

- Describe what sdmxlib 0.84 changes for sdmxlib-rest (GH-90)

### Miscellaneous

- **deps**: Adopt sdmxlib 0.84 (GH-90)
  - Requires `sdmxlib>=0.84,<0.85`, as statcatlib 0.13.0 does.
  - sdmxlib 0.84 quotes the DuckDB catalog name, so the 500 `detail` for a fan-out sidecar names the table as `"lake".side` where it named `lake.side`.

## [0.9.1] - 2026-11-02

### Miscellaneous

- **deps**: Adopt sdmxlib 0.82 (GH-87)
  - Requires `sdmxlib>=0.82,<0.83`. sdmxlib 0.82 reads an Inventory root of any event kind within format 1.x,
    where 0.81 skipped a kind it did not know. `docs/serving.md` shows a provider passing the Inventory's
    `manifest_sha256` to `LocalRegistry.edition`, which raises `ManifestError` on a mismatch.

## [0.9.0] - 2026-11-02

sdmxlib-rest now serves sdmxlib editions: it opens one with
`LocalRegistry.edition(path)`, reads manifest format 3.0 only, and requires
sdmxlib 0.81, whose Inventory reader accepts the `describe` roots statcatlib
writes. 0.8.0 required sdmxlib 0.72; this release moves straight to 0.81,
so a consumer takes sdmxlib's breaking changes from 0.73 to 0.81 with it.

**Needs** Python `>=3.14` and sdmxlib `>=0.81,<0.82`.

### Upgrading

- **Rebuild every catalog before upgrading.** sdmxlib 0.80 and later refuse a
  2.x manifest, and there is no compatibility path. Re-ingest each catalog
  with sdmxlib 0.81 (GH-81).
- **Type the registry as `sl.EditionRegistry`.** `OpenedCatalog.registry`,
  `CatalogRuntime.registry`, `get_registry` and the registry each seam
  receives (`SpliceContext`, `FilterContext`, `MessageAnnotator.annotate`)
  are `sl.EditionRegistry`. A seam annotated `sl.LocalRegistry` no longer
  type-checks (GH-68, GH-81).
- **`CatalogRuntime.token` falls back to the manifest's `edition_id`** when
  the provider sets no token (GH-81).
- **ETags change once for a service with an annotator fingerprint.**
  `effective_token` hashes `"v3"`, the token and the fingerprint, as sdmxlib's
  `effective_token` does. A service without a fingerprint keeps the edition id
  as its token (GH-68, GH-81).
- **`OverlayAnnotator`** takes `sdmxlib.edition.Overlay` documents, and its
  `merge=` takes `MergeHook` values. It gains `audience=`, and refuses an
  overlay that sets name or description texts (GH-68).
- **Readers must be at sdmxlib 0.81 before statcatlib writes a `describe`
  root.** sdmxlib 0.80 skips such a root and stays on the version before it
  (GH-84).

The runtime's own `token` names (`OpenedCatalog.token`, `get_token`,
`AvailabilityKey.token` and the rest) are unchanged.

### Bug Fixes

- **test**: Set `asyncio_default_fixture_loop_scope` for pytest 9.2

### Documentation

- Add the sdmxlib-rest docs site for the StatCat Suite hub, with the EGM
  contracts and design pages. The guide page "Serving a bundle" is now
  "Serving an edition".
- Rewrite the README, `CLAUDE.md`, docstrings and comments to the shared
  writing-style rules; add the README badges and AI-use note; install with
  `uv add` first.

### Testing

- The bench tier follows the rename: the pytest marker is `edition`, the
  variable `SDMXLIB_REST_BENCH_EDITION`, and the synthetic-bench stamp records
  `edition_id`. Old `.bench/` caches rebuild (GH-81).

### Miscellaneous

- Add the prose check to `just check`; bring the docstring checker level with
  statcatlib's; turn SLF001 off; parse breaking changes first in `cliff.toml`.

## [0.8.0] - 2026-10-23

Annotations can now change on a running deployment without serving stale
responses. An annotator that reports a fingerprint re-keys the structure
cache, the splices and the ETag, and `OverlayAnnotator` uses that to apply
sdmxlib annotation overlays at serve time. Unfiltered `componentID=all`
availability requests are answered in one scan. Every change adds to the API;
a 0.7.0 consumer upgrades without code changes, and its ETags stay the same.

**Needs** the same dependencies as 0.7.0: Python `>=3.14` and sdmxlib
`>=0.72,<0.73`.

### Features

- **Annotator fingerprints** (GH-40, closes GH-2). A `MessageAnnotator` may
  also implement `SupportsFingerprint`: `fingerprint() -> str`, which changes
  whenever `annotate` would produce different output. It is called on every
  request, so return a cached value or version counter; do no I/O.
  - `CatalogRuntime.effective_token` is a sha256 over `token` and the
    fingerprint. The structure cache (`StructureQuery.token`), splices
    (`SpliceContext.token`) and the ETag key on it; `get_effective_token` is
    its request dependency. With no fingerprint it equals `token`, so ETags
    are unchanged from 0.7.0.
  - `AvailabilityKey` and `annotate(token=)` keep the bare `token`:
    annotations cannot change availability, and an annotator can memoise per
    publication.
  - With a fingerprint, `Last-Modified` is the later of the publication time
    and the moment this process first saw the current fingerprint, at least
    one second past the previous value. A restart counts as a change, so
    clients refetch once after it.
  - `CompositeMessageAnnotator` runs several annotators in order; its
    fingerprint combines theirs. `annotator_fingerprint(annotator)` reads any
    annotator's fingerprint, or `""`.
- **`OverlayAnnotator`** (GH-41, `sdmxlib_rest.overlays`) applies
  `sdmxlib.bundle.Overlay` documents to every structure message before it is
  serialised. Build it with `OverlayAnnotator.from_files(paths, merge=...)`
  and swap overlays on a running deployment with `replace(overlays)`. Its
  fingerprint is the overlays' digests, so `effective_token` equals sdmxlib's
  `effective_token(manifest, overlays)`. Each request the structure cache does
  not answer copies every artefact an entry selects, so keep selectors
  specific, or fold a settled overlay into the bundle with
  `sdmxlib.bundle.fold_overlays`.

### Performance

- **Unfiltered `componentID=all` availability runs one combined aggregate**
  (GH-43, closes GH-36) where it ran one `DISTINCT` per dimension plus a
  `COUNT`. On DuckDB 2 this is about 15% faster on a ~500M-row census lake
  (0.85x on Linux, 0.78-0.85x on macOS). On a bundle with few rows and a very
  large geography it is slower: the synthetic `census` shape (20M rows, a
  580k-code geography) answers in 0.3-0.8 s where the loop took 0.3-0.4 s.

### Known costs

- **Full references on a very large codelist are expensive.** Since 0.7.0
  (GH-33), `detail=full` with `references=children` returns every code of
  every referenced codelist. On a 580k-code geography a dataflow request
  returns 95 MB in 3.8 s; with `detail=referencestubs` it takes 32 ms.

### Testing

- **Synthetic bundle tier** (GH-39, GH-42). `just bench-synthetic [shape]
  [seed]` builds a synthetic bundle from `tests/bench/shapes/` and runs the
  bundle tier on it: `large`, or `census`, modelled on the public 2021 Census
  Profile. `just bench-profile` writes a real bundle's shape to the gitignored
  `tests/bench/shapes/local/`. A structure-route tier checks stubs, stubbed
  references, French names and SDMX-ML against the bundle's largest codelist.
  `.github/workflows/bench.yml` runs the tier on Linux, without blocking a
  merge.
- **Cold-cache tests skip where eviction does not cool the cache** (GH-44),
  as on a VM whose host caches its disk, and name the times measured.

## [0.7.0] - 2026-10-23

Moves to sdmxlib 0.72, which runs on DuckDB 2 and Python 3.14 and publishes a
bundle with a manifest. Caches and ETags now key on that manifest's token, so a
bundle republished with a manifest is never served stale. `detail=full` returns referenced
artefacts in full, and gzip responses use isa-l on every supported Starlette.

**Rebuild your bundles before upgrading** if sdmxlib 0.67 or earlier built
them, which is every bundle built alongside sdmxlib-rest 0.6.x. sdmxlib 0.68
moved the store schema from 2.19 to 2.48. sdmxlib 0.71 and later refuse such a
bundle on open with `sl.StoreSchemaError`; sdmxlib 0.68 to 0.70.1 emptied it
instead (sdmxlib#57). A bundle built by sdmxlib 0.68 or later opens unchanged.

**Needs** Python `>=3.14` and sdmxlib `>=0.72,<0.73`, with DuckDB `>=2.0`,
polars `>=2.0`, pyarrow `>=26`, Starlette `>=1.5`, FastAPI `>=0.133`, loguru
`>=0.7.3` and orjson `>=3.11.1`.

### Upgrading

1. Move the service to Python 3.14.
2. Rebuild every bundle with sdmxlib 0.72 (statcatlib `>=0.9` builds on it),
   and publish it with `sdmxlib.bundle.write_manifest`.
3. Rename `build_id` to `token` in your `StructureCache`, `AvailabilityValues`,
   splices and `MessageAnnotator` (below).
4. Upgrade sdmxlib-rest. A bundle written by sdmxlib 0.70 or later cannot be
   opened by sdmxlib 0.69 or DuckDB 1.5, so roll back by restoring the old
   bundles too.

### Breaking

- **Caches and the ETag key on `token`** (GH-25). `StructureQuery`,
  `AvailabilityKey` and `SpliceContext` carry `token` in place of `build_id`,
  and `MessageAnnotator.annotate` takes `token=`. `CatalogRuntime.token` is the
  provider's `OpenedCatalog.token` if it sets one, else the sdmxlib bundle
  manifest's `token`, else `build_id`. A bundle without a manifest keeps its
  0.6.x ETags. `build_id` and `built_at` stay on `OpenedCatalog` and the
  runtime as the bundle's identity; `get_token` is the new request dependency.
- **`detail=full` returns referenced artefacts in full** (GH-32). With
  `references=children`, `descendants` or `all`, the referenced codelists,
  concept schemes, hierarchies and DSD came back as stubs whatever `detail`
  said, which SDMX-REST 2.2.2 does not allow. Such a request now reads every
  code of every referenced codelist. A client that wants stubs asks for
  `detail=referencestubs`. The shapes .Stat sends (`allcompletestubs`,
  `referencepartial`) are unchanged. A splice that hydrates codelists on
  `ctx.hydrate` now finds them already full.
- **sdmxlib owns `bundle.manifest.json`.** A builder that writes its own file
  under that name gets `sl.ManifestError` when the bundle opens. Republish
  with `sdmxlib.bundle.write_manifest`, carrying your own fields in `product`.
- **The unwritable-content 500 lists no `severity`** per issue: sdmxlib's
  `ValidationIssue` dropped it.
- **`AvailabilityValues`:** a `KeyValue`'s values are `RegionValue`s; read
  `.value`. Building one from strings still works.

### Fixed

- **A republish under the same `build_id` served stale responses** (GH-25).
  Caches kept the old bodies, and a client revalidating with `If-None-Match`
  got a 304 for them. The manifest token changes at every publication, and
  `Last-Modified` now follows the same source, so `If-Modified-Since` behaves
  the same way.
- **gzip responses skipped isa-l on Starlette below 1.4** (GH-1). The
  responder overrides the `compressor` property Starlette 1.4 introduced, so on
  older releases every response went through stdlib gzip: about 3x slower and
  larger, with identical bytes once decoded. Starlette 1.4 itself failed every
  compressed response with a `TypeError`, hence the `>=1.5` floor. A test now
  asserts which compressor ran.
- **`LICENSE` is the Apache License 2.0 text** (GH-23). The file shipped up to
  0.6.4 differed from the apache.org text in about 130 lines, while the package
  declared `Apache-2.0`. It is now the apache.org text with the copyright line
  filled in.

### Internal

- pyrefly is the only type checker, over `src`, `tests` and `tools`; every
  type-check suppression is a `# pyrefly: ignore[kind]`, and ANN401 is on
  (GH-8, GH-26).
- `just check` gained the suite's gates: a docstring check (Google style, no
  Sphinx roles), an `Any` ratchet, a package-index guard, and ruff warnings
  failing `lint` (GH-28, GH-29). pytest runs strict, with warnings as errors.
- A `test-floors` CI job runs the unit suite with every direct dependency at
  its floor (GH-34).
- Release recipes follow sdmxlib's five steps, ending in `release-5-pypi`
  (GH-27).
- `tests/test_synthetic_bundle.py` serves the routes from a published
  synthetic bundle and checks `/availability` against sdmxlib's DSL (GH-31).
  `tests/test_library_import_boundary.py`, which the package docstring has cited
  since 0.1.0, now exists (GH-21).
- The project lives on GitHub; issues there are written `GH-N`.

## [0.6.4] - 2026-10-22

Restores the references in a structure listing. Upgrade if any client asks for
a wildcard or `latest` listing with `references=`, as .Stat's structure
listings do.

### Fixed

- **A wildcard listing inlines its references again.** A wildcard or `latest`
  structure request with `references=` returned the queried artefacts and none
  of their references: `/structure/dataflow/all/all/all?references=children`
  came back without the DSDs, concept schemes and codelists that the same
  request for one dataflow inlines. Listings dedupe references by URN, and the
  URN was built by calling sdmxlib's `urn` as a factory. sdmxlib 0.50 made `urn`
  a property, so every reference was skipped as unidentifiable. This has been
  broken since the move past sdmxlib 0.50. A single-artefact request was never
  affected.

## [0.6.3] - 2026-10-22

Makes a fresh install work again, and moves the project to GitHub. Upgrade if
you resolve dependencies without a lockfile: 0.6.2 installed today pulls in
DuckDB 2.0 and fails every `/availability` request.

### Fixed

- **Caps `duckdb<2`.** DuckDB 2.0 removed `DuckDBPyConnection.pl`, which the
  sdmxlib releases this package allows call. The cap lifts when we move to an
  sdmxlib release that supports DuckDB 2.
- The `version=latest` and wildcard structure lookups read an artefact's agency
  as `agency_id`, not `getattr(maintainer, "id", None)`, so they can no longer
  build a URN with no agency. Found by pyrefly 1.4; the dev floor is now 1.4.0.

### Changed

- **The project lives at
  [github.com/StatCat-Suite/sdmxlib-rest](https://github.com/StatCat-Suite/sdmxlib-rest).**
  Its history there starts at 0.6.2; earlier history and the issue tracker
  stay readable on GitLab. A bare `#N` in the tree means the GitLab issue;
  GitHub issues are written `GH-N`.
- `asOf`'s OpenAPI description and 501 detail say the service runs one bundle
  "per process", not "per pod".
- The flag marking the zipfile isa-l patch is renamed
  `zipfile._sdmxlib_rest_isal_patched`. The patch is idempotent, so a consumer
  still setting the old flag only patches twice to the same effect.

## [0.6.2] - 2026-10-08

Lets consumers take sdmxlib 0.67, which fixes three bugs filed from here and
makes the per-request `/availability` overhead ~22% smaller. No code changes.

### Changed

- **Allows sdmxlib 0.67** (`>=0.65,<0.68`, was `<0.67`). The floor stays 0.65,
  which `/availability` needs for `Query.agg` and `sl.len()`. Of note in 0.67.0:
  - an organisation-scheme version is `1.0` in every format (sdmxlib#416), and
    the SDMX-JSON writer refuses a version its schema cannot carry (#417);
  - every `Ref` field wraps an `SdmxUrn` and **refuses URN text** (#418). A
    consumer that builds artefacts with a URN string in a reference field now
    gets an error at construction; wrap it with `SdmxUrn.parse` or `urn_for`.
    Nothing in this library did;
  - each artefact's spine is read once (part of #426), taking
    `registry.observations()`, which `/availability` pays once per request, from
    15.7 to 12.3 ms on a large census bundle.

  0.66.1, tagged upstream but never published, is included in 0.67.0.

## [0.6.1] - 2026-10-07

Lets consumers take sdmxlib 0.66. No code changes.

### Changed

- **Allows sdmxlib 0.66** (`>=0.65,<0.67`, was `<0.66`). 0.66.0 is typing-only:
  a return-widening audit, `SdmxUrn.parse(text)` typed `SdmxUrn[object]`
  (sdmxlib#399), and pyrefly as sdmxlib's sole checker. The floor stays 0.65,
  which `/availability` needs for `Query.agg` and `sl.len()`.

## [0.6.0] - 2026-10-07

`/availability` now runs on sdmxlib's query DSL instead of SQL it built itself,
which finishes the milestone that started with measuring it. Answers are
identical to 0.5.x on every request shape tested against a large census bundle.
What changes for a consumer is where the rows are read from: the registry's own
data plane, not `meta_conn`. Breaking for a provider whose lake is attached only
to some other connection; the migration is below.

Also: content sdmxlib refuses to serialise now produces a 500 that names the
artefact and the rule, and error responses are no longer stamped cacheable.

**Needs sdmxlib `>=0.65,<0.66`** (was `>=0.62.2`). The route calls `Query.agg` and
`sl.len()`, which 0.65 introduced (sdmxlib#414).

### Breaking

- **`/availability` reads observations through `registry.observations(flow)`**
  (#6). The c[] operators, key filters, `startPeriod`/`endPeriod`, the
  per-component value lists, the filtered `componentID=all` single scan and the
  sidecar join are all sdmxlib's now (sdmxlib#412, #413, #414). The hand-built
  SQL, its `LIKE` escaping, the sidecar-join derivation and the WHERE-text search
  that decided when to join are gone.

  **Migrating.** The registry a `CatalogProvider` returns must reach its lake on
  its own connection. `LocalRegistry.bundle(path)` does, attaching lazily on the
  first observation query, and so does pinax's `Catalog`. A lake attached only to
  `meta_conn` (or any other connection) is invisible to the DSL, and every
  `/availability` request will fail. `meta_conn` is still required: it is
  handed to `ComponentFilterShaper`, `MessageAnnotator` and `MetadataStore`.
  A shaper's `SqlRelation` values must be built on the registry's connection,
  which they are when they come from `registry.query(...)`.

  **A series-attributes sidecar with duplicate join keys is refused** with a
  500 that names the flow and the table (#8). Joining it would multiply every
  observation it matched, and the "(N observations)" badge came back inflated
  with nothing to say so. sdmxlib refuses when the flow's query root is built,
  so every query on such a flow is refused, not only the ones that join. The
  defect is the producer's, and belongs in a publish-time check there.

  **Cost.** Warm requests on small flows carry ~10-20 ms more than 0.5.x, the
  time `registry.observations()` spends re-reading the flow, DSD and binding on
  every call (sdmxlib#426). On large flows the query dominates and it is noise.
  Unfiltered requests served by `AvailabilityValues` do not pay it.

### Added

- **A 500 for unwritable content says what failed** (#10). sdmxlib refuses to
  serialise content no format can carry: a component with no
  `ConceptIdentity`, a metadataflow with no targets, a `MetadataSet` version
  SDMX-JSON rejects. That used to reach clients as a bare
  `Internal Server Error`. Now a JSON body lists each issue's `path` (artefact
  and field) and `message` (the rule), plus the request `target`, and logs the
  same. Installed on the app and on every mount. There is deliberately no switch
  to turn validation off.

### Fixed

- **Error responses were stamped cacheable.** `ConditionalGetMiddleware` added
  `ETag` and `Cache-Control` to every response whatever its status, so a 500 was
  publicly cacheable for up to an hour stale. Worse, a client revalidating with
  its ETag got a 304, telling it to keep the error. Only 2xx responses are
  stamped now.
- **`mode=available` dropped `startPeriod`/`endPeriod` for every component**,
  not only the time dimension's own query. With `startPeriod=2021`, SEX listed
  values that exist only in 2020.
- **`key_dimension_ids` survived a bundle reopen.** Its memo was module-level and
  keyed on the flow URN alone, so a runtime closed and reopened in-process at a
  new build kept parsing dotted keys against the previous build's dimension
  order. It is now per registry, and the signature is unchanged.

### Internal

- The test fixture is a real bundle (`meta.duckdb` + `lake.ducklake` +
  `parquet/`, opened with `LocalRegistry.bundle`), because the DSL reads through
  the registry's data plane. `mode=available` gained the filtered-request
  coverage it never had, and the case the old sidecar-join search existed for (a
  shaper constraining a sidecar column the request never named) is now pinned as
  route behaviour.
- `CatalogRuntime.schema_inspector`, added on main for #8 and never released, is
  gone again: the DSL owns the inspector.

## [0.5.1] - 2026-10-05

Two fixes for large codelists, both found porting the first consumer and both inside the
route where no consumer cache can reach them. Responses are unchanged — a new
round-trip test proves it field for field in all three formats.

### Fixed

- A stub request for a codelist or hierarchy no longer loads its items.
  `/structure/{type}/...` with `detail=allstubs` or `allcompletestubs` loaded the
  queried artefact in full before looking at `detail`, only to stub it — and in a
  listing that was every codelist in the catalogue. The load existed to hand the
  references walk a materialised object, but no walker acts on a codelist or a
  hierarchy, so it was spent for nothing whatever `references` said, including
  the `references=children&detail=allcompletestubs` shape .Stat sends for
  structure listings. Measured against 0.5.0 with a 100k-code codelist: one
  codelist 653 ms → 8 ms, a stub listing 610 ms → 15 ms, the .Stat shape
  598 ms → 14 ms; responses identical. `detail=full` still loads, unchanged.
  Distinct from the #9 fix, which covered codelists *referenced by* the queried
  artefact; this is the queried artefact itself.

- `references=` materialised every referenced codelist in full instead of
  stubbing it from its lazy wrapper (#9). Eleven call sites stubbed with
  `_stub_lazy(x) or _stub(_materialize(x))`; sdmxlib 0.62 gave `Codelist` a
  `__len__`, so the stub — its codes emptied by design — became falsy and every
  site threw it away and materialised the codelist to stub it again. That costs
  ~5.6 ms per thousand codes: 12 ms for 619, 565 ms for 100k, about 3 s per stub on
  a codelist of half a million codes, on every request and inside the route where no consumer
  cache can reach it. Present since 0.2.0, the release that moved to sdmxlib 0.62.
  `/structure` and `/availability`'s `references=` paths were both affected.

  All eleven now go through one `_stub_of` that tests against `None`. Only
  `Codelist` is sized today, but the other ten sites were one sdmxlib release
  away from the same bug, and an AST guard test now fails if the `or` form
  reappears anywhere in the package.

  **Responses are unchanged** — byte-identical apart from the `prepared`
  timestamp, measured on `/structure?references=children`,
  `/availability?references=codelist` and `/structure/codelist?detail=allstubs`.
  That took a second fix: the lazy stub copied a hand-kept list of six fields and
  so dropped annotations, validity dates, `uri` and extensions, while artefacts
  with no lazy wrapper kept them. Since 0.2.0 the bug had been routing codelists
  through the materialising path, so clients have been receiving those fields;
  the lazy stub now derives its fields from the concrete class, and a test
  asserts it equals the materialised stub for both `Codelist` and `Hierarchy`.
  Measured with a 100k-code codelist: `references=children` 614 ms → 32 ms,
  `references=codelist` 636 ms → 31 ms.

  Not changed: requesting a large codelist *itself* with a stub `detail` still
  materialises it once, because the references walk is handed the full object.

### Internal

- A round-trip test (`tests/test_round_trip.py`): request a response, parse it
  back with sdmxlib's reader, and compare every codelist field against the
  registry, in SDMX-JSON 2.0, SDMX-ML 2.1 and SDMX-ML 3.0. Nothing is listed field
  by field, so a field dropped anywhere — stub builder, serialiser, splice — fails
  whichever field it is. Run against the first version of the #9 fix, which
  dropped annotations, `uri` and validity dates from lazy stubs, it fails every
  stub route in every format; the speed tests that version shipped with did not.
  A companion test fails when sdmxlib adds a `Codelist` field the rich fixture
  leaves at its default, since a round trip only checks what the fixture sets.
  `isFinal` is excluded for SDMX-JSON 2.0 and SDMX-ML 3.0 only — it exists solely
  in the SDMX-ML 2.1 schemas — and each exclusion is asserted to be a real loss,
  so it fails rather than hides if a format starts carrying the field.
- The shared test fixture built concept references by appending the id to the
  scheme URN, giving `ConceptScheme=AG:CS_POP(1.0).REF_AREA` — an item URN with
  its scheme's class name. JSON readers accept it; the SDMX-ML 2.1 reader rejects
  it as schema-invalid. No test parsed an XML response back until the round trip,
  so every route test had been running on an invalid DSD. Built with
  `Concept.urn_for` now.

## [0.5.0] - 2026-10-05

Availability precompute moves from rendered responses to value lists. A consumer
that baked responses now bakes the per-component values and a count, and the
library renders them — so one precomputed entry serves every format, language and
request spelling, where the old seam needed a slot for each and still missed
`?lang=fr`. Breaking for any consumer implementing `AvailabilityCache`; the
migration is below.

Also: the middleware chain gets behavioural coverage rather than just an order
assertion, and the bench tier can measure a cold cache repeatably — which
corrected a cold-cache figure that had been informing a design decision.

### Breaking

- **`AvailabilityCache` is replaced by `AvailabilityValues`** — a seam over value
  lists rather than rendered responses (#7). `availability_cache.py`,
  `AvailabilityQuery`, `NullAvailabilityCache`, `CatalogRuntime.availability_cache`
  and `get_availability_cache` are gone; their replacements are
  `availability_values.py`, `AvailabilityKey`, `ResolvedAvailability`,
  `NullAvailabilityValues`, `CatalogRuntime.availability_values` and
  `get_availability_values`.

  The old key was the raw request path and query string plus both negotiation
  headers, so every client spelling was its own slot. A consumer baking files had to plant
  each under every accept variant and query suffix, and still missed `?lang=fr`
  and the whole 2.2.2 path. The new key is `(build_id, flow_urn, component_id)`: mode,
  format, language, `references=` and `dimensionAtObservation` change the
  rendering and not the values, so one entry serves every one of them.

  **The seam is consulted only for unfiltered requests**, judged after the
  `ComponentFilterShaper` runs — a shaper can add a constraint the URL never
  named, and a precomputed unfiltered answer would then be wrong. Precompute can
  only cover that case anyway, since nobody can bake every filter combination;
  restricting the seam to it is what keeps the key free of any filter
  normalisation. Mode drops out for the same reason: with no constraints,
  `mode=available` relaxes nothing and returns what `mode=exact` does.

  **Migrating.** A consumer that baked rendered responses now bakes value lists
  and a count — far smaller, and format-free — and returns them from `lookup`.
  `store` is offered the scanned values on a miss, so a consumer with no bake can
  still scan once per build. Repeat-caching *filtered* answers is memoisation
  rather than precompute, and belongs in an HTTP response cache installed through
  `create_app(outer_middleware=...)`; it sits outside compression there, so it
  must key on `Accept-Encoding` as well as `Accept` and `Accept-Language`.

### Added

- `sdmxlib_rest.responses.availability.render_availability()` renders an
  availability response from value lists and an observation count, with no scan.
  Everything after the computation — `DataConstraint` synthesis, the
  `references=` walk, 204-on-empty, XML/JSON negotiation, the `obs_count`
  annotation .Stat reads, localisation — now lives behind one call, which the
  route itself uses. A consumer holding precomputed values gets a conformant
  response without reimplementing the format, and there is one renderer rather
  than a live one and a baked one that can drift (#7). `registry` stays required
  because the `references=` walk resolves artefacts out of the flow's DSD; that is
  the one part a consumer cannot serve from baked values alone.

### Fixed

- `_install_middleware`'s docstring claimed `ConditionalGet` must be innermost
  because its ETag "hashes the uncompressed body", so moving it outward would
  make ETags vary with compression. It does not hash the body: the signature is
  `version|build_id|path|query|accept|resolved_lang`, computed before the app
  runs. The ETag is compression-independent by construction, and the only
  adjacency a reorder provably breaks is `LangOverride` sitting outside it. The
  docstring now says that, with the test that defends it named.

### Internal

- The bundle tier can measure a **cold** cache repeatably.
  `Bundle.evict_page_cache()` drops the lake's parquet files with
  `POSIX_FADV_DONTNEED`, which evicts clean pages and needs no privileges, and
  `test_eviction_actually_cools_the_cache` fails if that ever stops biting —
  without it every cold assertion would silently measure the warm regime.

  This corrected a conclusion. A 43.91 s figure taken as `mode=available`'s cold
  cost was a first-ever-run in a fresh process, also paying extension load,
  DuckLake metadata and first file opens. Re-measured with eviction, the
  per-dimension loop beats the single-scan `FILTER` form in **every** regime
  (cold 1.03x-1.62x, warm 1.03x-5.49x), so `mode=available` keeps its N+1 loop
  as a measured choice — and sdmxlib is not asked for the column-level
  `unique(where=…)` the earlier reading had made look necessary.
- Fan-out sidecar coverage for #8: a 1:1 sidecar leaves `COUNT(*)` alone, a 3x
  fan-out turns 6 observations into 18, and the `EXISTS` form is immune at fan
  1/3/7. Synthetic and unit-level, so they run in `just ci` — no real bundle has
  a fan-out sidecar, which is why the defect has never shown up in practice.
- The middleware chain has behavioural coverage, not just an order assertion
  (#1). Thirteen tests drive real requests through the stack and pin what each
  adjacency protects: an ETag that survives compression, a `?lang=` override
  that hashes identically to the equivalent header, the two-part SDMX version
  token on the wire, a perf tap that records wire size and the client's original
  method, and a CORS preflight a consumer's own middleware cannot reject. Each
  was watched to fail against a real reorder of `_install_middleware`.

## [0.4.0] - 2026-10-02

Two defects in `/availability`'s hand-built SQL, found by measuring it against a
real bundle for the first time, plus the benchmark tier that found them. One is a
correctness fix a consumer should take deliberately: the observation count this
service reports could be silently inflated.

The minor bump rather than a patch is the `duckdb` floor — raising it can change
what a consumer resolves, which is more than a patch should do.

### Changed

- `duckdb` is now `>=1.5.5`, up from `>=1.1`. Nothing was tested below 1.5.5 and
  nothing could resolve below it either — sdmxlib requires `>=1.5.5` and is a
  hard dependency — so the old floor advertised support that was never exercised,
  and would have become real if sdmxlib ever relaxed. No upper bound: sdmxlib's
  runtime scan-integrity guard refuses a store whose scans lose rows whatever
  version is installed, so a DuckDB upgrade is a performance decision rather than
  a correctness risk. 1.5.6 measured as indistinguishable from 1.5.5 on every
  availability query shape, so there is no urgency either way.
- `/availability`'s `componentID=all` combined aggregate is now used **only when
  a filter narrows the scan**. Unfiltered it loses to the per-dimension loop by
  2.8x — each unfiltered `DISTINCT` is cheap while the combined form pays to
  materialise a large sorted array — and unfiltered is the dominant
  .Stat request. Filtered it wins by 1.1x-4.8x, because any predicate makes every
  `DISTINCT` pay a scan of its own and one scan then beats six. Measured
  2026-10-01 on a large census bundle; the comment carries the table and the date, since
  the number it replaces was true when written and then silently expired.

### Fixed

- `/availability` appended the series-attributes `LEFT JOIN` to every query it
  built, `COUNT(*)` included. DuckDB elides it for a single-column `DISTINCT`
  but cannot for `COUNT(*)` — a LEFT JOIN whose right side has duplicate keys
  legitimately changes the count — so the join was paid in full on the one shape
  that can never need it: **126x-1301x** on a ~500M-row bundle,
  ~2.2x on a whole availability request. The join is now emitted only when the
  query references a column the sidecar alone carries.

  This was also a latent correctness bug. On a bundle whose sidecar is 1:1 the
  joined count is right by luck; on one whose sidecar fans out, the `obs_count`
  shipped to .Stat for its "(N observations)" badge was silently inflated.

- The `componentID=all` combined aggregate carried no join at all, which is
  wrong whenever a `c[]` filter reaches a sidecar-only column — `mode=exact`
  admits such a filter, and the aggregate was then computed over the unjoined
  table. It now takes the same conditional join as every other shape.

### Internal

- A bundle-tier benchmark (`tests/bench/`, `just bench <dir>`) that asserts
  **ratios, not wall times**. The same query drifted 2x between identical runs
  on page-cache state alone while every ratio held, so each assertion is a ratio
  against the same query without the clause under test. Opt-in via
  `SDMXLIB_REST_BENCH_BUNDLE`; skipped without a bundle, and deselected from
  `just ci`. It prices the two defects in milestone 1 — the unconditional
  sidecar join on `COUNT(*)` and the `componentID=all` combined aggregate — and
  records whether the bundle's sidecar is 1:1, since that is what decides
  whether the shipped `obs_count` is correct.

## [0.3.1] - 2026-10-01

### Changed

- `sdmxlib` is now `>=0.62.2,<0.64`. 0.63.0 carries no breaking change — three
  additive features (`ref_to`, `coded_as="string"`, `scan_csv` resolving the
  structure a file names) and a variance fix — and none of it touches a path
  this package uses, so excluding it bought nothing. The range spans two minors
  rather than moving to one: the full gate is green on 0.62.2 and 0.63.0 both,
  and a consumer already pinned to 0.62.2 should not have to move to take this.
  The upper bound stays real, because sdmxlib ships no deprecation shims.

## [0.3.0] - 2026-10-01

sdmxlib 0.62.2 closed both seams this package was patching around
([sdmxlib#406](https://gitlab.com/pinax-suite/sdmxlib/-/work_items/406)), so the
patches go.

### Breaking

- `responses/urn_injection` is deleted, with `inject_urns` and
  `inject_urns_in_place`. sdmxlib's SDMX-JSON writer now emits
  `links[rel="self"]` on every maintainable, from the single `_maint_fields`
  path every artefact DTO goes through.
- `run_structure_splices` no longer takes `inject_urns`. There is no
  library-owned built-in splice left to order around, so a consumer's splices
  are simply run in the order it registered them.
- Requires `sdmxlib>=0.62.2,<0.63`, which is where both of the above land.

A consumer that registered its own URN splice should delete it rather than keep
it: the top-level `urn` property that splice also wrote is **not** valid
SDMX-JSON 2.1, whose schema closes every object with `unevaluatedProperties`.
sdmxlib emits only the `links` form for that reason, and the .Stat Suite client
reads only that form anyway.

### Changed

- The two `/metadata` routes ask `registry.get(..., expect=sl.MetadataSet)`
  instead of filtering an `isinstance` over a union. The runtime check and the
  static narrowing were always one operation there — a stored row may name
  something that is not a MetadataSet, and before the filter existed such a row
  reached the writer as one and failed there.

### Added

- `test_a_maintainable_states_its_own_urn_in_links` pins the self-URN now that
  this package no longer writes it, including the deliberate absence of the
  top-level property.

### Internal

- `just release-4-push` publishes the curated `CHANGELOG.md` section via
  `--notes-file` instead of regenerating notes with `git-cliff --latest`. The
  generated form contradicts the entry curated two steps earlier — v0.2.1 is
  the worked example, where cliff listed a `uv_build` range that lost a merge
  and never shipped. Extraction runs before the push, so a missing or empty
  section aborts while it is still local rather than leaving a pushed tag with
  no release attached.

## [0.2.1] - 2026-09-23

Maintenance. No route, seam or runtime behaviour changes — the only thing a
consumer can observe is the build-backend range and some annotations that were
always implied.

### Changed

- `build-system.requires` is now `uv_build>=0.11.6,<0.13.0`. The old
  `<0.12.0` ceiling excluded the uv most installs now carry, so `uv build`
  warned and anyone building the sdist from source resolved a backend the
  metadata declared unsupported. The upper bound stays real rather than being
  dropped: uv_build is pre-1.0 and its minors may change build behaviour.
- Annotations on the response splices and the structure/metadata route
  helpers, tightened to satisfy pyrefly's strict preset. The only one on an
  exported name: `inject_urns_in_place` and `inject_urns` now say
  `dict[str, Any]` where they said a bare `dict`. The rest are internal, and
  no signature changed shape.

### Internal

- `pyrefly` joined `just check`. The findings backlog inherited from the
  extraction is burned down to 0 (one documented suppression remains, for a
  gap in pyrefly's attrs plugin), and a green gate that only runs on request
  stops being a gate.

## [0.2.0] - 2026-09-23

Ported to sdmxlib 0.62. sdmxlib 0.50 deleted `FederatedCatalog` — the type this
package was built on — so the provider seam now hands back a `LocalRegistry`.
sdmxlib breaks cleanly between minors and ships no deprecation shims, so this
release pins a single minor.

### Breaking

- `OpenedCatalog.catalog` is now `OpenedCatalog.registry`, typed
  `sl.LocalRegistry`. A provider's `open()` returns `registry=` instead of
  `catalog=`.
- `CatalogRuntime.catalog` is now `CatalogRuntime.registry`.
- The FastAPI dependency `get_catalog` is now `get_registry`.
- `MessageAnnotator.annotate` and `FilterContext` take `registry=`, not
  `catalog=`.
- Requires `sdmxlib>=0.62,<0.63`.

Named `registry` rather than kept as `catalog` because a field called `catalog`
holding a registry is the drift sdmxlib spent 0.50 removing. Typed concretely
rather than behind a Protocol because `binding_for` — which every data-plane
helper needs — exists only on `LocalRegistry`; 0.48's `FederatedCatalog` was
equally concrete, so nothing previously open is narrowed.

### Fixed

- Every gzip-eligible response over `gzip_minimum_size` crashed mid-send
  against Starlette 1.4. `_IsalGZipResponder` skipped `GZipResponder.__init__`
  to install its own `IGzipFile`, but Starlette had moved to a
  `zlib.compressobj` behind a `compressor` property and added
  `thread_minimum_size`; the subclass set neither, so the responder raised
  `AttributeError` after the response had started and clients received a
  truncated body.
- `/availability` responses could not be serialised at all under sdmxlib 0.62,
  which validates on serialise: the synthesised `DataConstraint` carried no
  name, and every `NameableArtefact` requires one.

### Changed

- `_shared_join_columns` asks the DuckDB connection for a table's columns
  instead of the data store, which 0.62 exposes only through a private
  `LocalRegistry` member. The connection is also the one the route runs the
  JOIN on, so the two can no longer disagree.
- Dotted keys are parsed against `DataStructure.key_slot_ids("3.0")`. Every
  path this package publishes is SDMX-REST 2.2.2 grammar, where the time
  dimension is a key slot; a 1.5 surface is a consumer's forwarder.

### Added

- Route-level test coverage for the structure, metadata and availability
  planes, which previously had none — 44 tests to 94.

## [0.1.0] - 2026-08-05

Initial release. Extracted from its first consumer, where the package was
developed in place against a production service and its test suite before being split out.

### Added

- Structure, metadata and availability route planes.
- `create_app` — middleware stack, runtime sharing across mounts, multi-spec docs page.
- Seam Protocols on `CatalogRuntime`, each with an inert default:
  `CatalogProvider`, `SpliceRegistry`, `StructureCache`, `AvailabilityCache`,
  `MetadataStore`, `ComponentFilterShaper`, `MessageAnnotator`.
- `sdmxlib_rest.data` — data-plane helpers (parameter parsing, projection,
  paging headers, binding-driven SQL fragments, arrow→CSV/parquet encoders).
  The `/data` route itself stays with the consumer, by design.
- Middleware: conditional GET/ETag, selective gzip, HEAD→GET, language
  override, SDMX version advertisement, unknown-query-param guard, perf log,
  OpenAPI vendor markers.
