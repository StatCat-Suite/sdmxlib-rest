"""Mark vendor parameters + paths in the published OpenAPI document.

The OpenAPI spec allows `x-`-prefixed extensions on any object. We use
``x-vendor: true`` to tag query params + paths that a service exposes beyond
the SDMX-REST contract. Consumers
generating spec-conformant SDKs (openapi-generator and friends) can
filter these out by walking the spec for the marker.

Applied as a post-processor on the FastAPI app's ``openapi()`` cache so
the published ``/openapi.json`` and ``/v1/openapi.json`` carry the
markers. See `apply_vendor_markers`.
"""

from __future__ import annotations

from typing import Any, Final, TypeIs

# Vendor query parameters across all routes. The shared
# `apply_vendor_markers` walks every operation and tags any
# parameter whose name is in this set as ``x-vendor: true``.
_VENDOR_PARAM_NAMES: Final[frozenset[str]] = frozenset(
    {
        # /data extensions
        "format",
        "pivot",
        "debug",
        "_chunk",
        # /metadata listing cap
        "limit",
        # HTTP header — declared via fastapi.Header(alias="Range"); appears as
        # a parameter in OpenAPI although it is a request header.
        "Range",
    },
)

# Path templates we expose that aren't part of any SDMX-REST spec version.
# Treated as the route's own ``x-vendor: true`` at the path-item level so
# every operation under them is implicitly vendor.
_VENDOR_PATH_TEMPLATES: Final[frozenset[str]] = frozenset(
    {
        # Synthesised ContentConstraint endpoint for .Stat (cached per dataflow).
        "/v1/contentconstraint/{agencyID}/{resourceID}/{version}",
        "/contentconstraint/{agencyID}/{resourceID}/{version}",
        # SDMX 2.1 envelope shim over SDMX 3 Hierarchy.
        "/hierarchicalcodelist/{agencyID}/{resourceID}/{version}",
        "/v1/hierarchicalcodelist/{agencyID}/{resourceID}/{version}",
        # SDMX 3-only binding artefact (no 1.5 / 2.2.2 spec entry).
        "/v1/hierarchyassociation/{agencyID}/{resourceID}/{version}",
        # Liveness probe.
        "/health",
        # Optional UI sub-app.
        "/explorer",
    },
)


def _is_json_object(value: object) -> TypeIs[dict[str, object]]:
    """Whether ``value`` is a JSON object; its keys are strings, as JSON's always are."""
    return isinstance(value, dict)


def _is_json_array(value: object) -> TypeIs[list[object]]:
    """Whether ``value`` is a JSON array."""
    return isinstance(value, list)


def _tag_vendor_param(param: dict[str, object]) -> None:
    """Set ``x-vendor: true`` on one OpenAPI parameter object."""
    param["x-vendor"] = True


_PATH_ITEM_NON_METHOD_KEYS: Final[frozenset[str]] = frozenset(
    {"parameters", "summary", "description", "servers", "$ref"},
)


def _tag_vendor_operation(op: dict[str, object]) -> None:
    """Set ``x-vendor: true`` on one OpenAPI operation object."""
    op["x-vendor"] = True


def apply_vendor_markers(spec: dict[str, Any]) -> dict[str, Any]:
    """Mutate an OpenAPI document in place, adding ``x-vendor: true`` to vendor params + ops.

    Vendor paths get the marker stamped on every operation under them.
    Swagger UI 5.x renders a path-level ``x-vendor`` sibling of ``get`` /
    ``post`` as a phantom "invalid" operation at the bottom of the docs page.
    Per-operation extensions are well-known territory and render cleanly.

    Idempotent — re-running on an already-marked spec doesn't double-write.
    Returns the same dict for caller convenience.
    """
    paths = spec.get("paths") or {}
    for path_template, path_item in paths.items():
        if not _is_json_object(path_item):
            continue
        path_is_vendor = path_template in _VENDOR_PATH_TEMPLATES
        for method_name, op in path_item.items():
            if method_name in _PATH_ITEM_NON_METHOD_KEYS or method_name.startswith("x-"):
                continue
            if not _is_json_object(op):
                continue
            if path_is_vendor:
                _tag_vendor_operation(op)
            params = op.get("parameters")
            if not _is_json_array(params):
                continue
            for param in params:
                if _is_json_object(param) and param.get("name") in _VENDOR_PARAM_NAMES:
                    _tag_vendor_param(param)
    return spec


__all__ = ["apply_vendor_markers"]
