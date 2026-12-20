"""An MSD's references reach the codelist a metadata attribute takes from its concept (GH-116).

A metadata attribute that states no representation of its own takes its
concept's core representation. sdmxlib 0.100 stores only the attribute's own
as `local_representation` and reads the concept's through `representation`.
The reference walk reads `representation`, as the DSD walk does through
`DataStructure.all_codelists`, so `references=children` on the MSD inlines the
codelist the concept names: a client needs it to label the attribute's values.
"""

from __future__ import annotations

from collections.abc import Iterator

import pytest
import sdmxlib as sl
from fastapi.testclient import TestClient

from tests.conftest import AGENCY, World, build_app, build_world, istr

pytestmark = pytest.mark.unit

_GEO = sl.Codelist.urn_for(agency="AG", id="CL_GEO", version="1.0")


def _core_coded_msd(registry: sl.LocalRegistry) -> None:
    registry.add(
        sl.ConceptScheme(
            id="CS_CORE",
            maintainer=AGENCY,
            version="1.0",
            name=istr("Concepts with a core representation"),
            concepts=sl.ItemList(
                [sl.Concept(id="GEO_NOTE", name=istr("Geography note"), core_representation=registry.ref(_GEO))]
            ),
        )
    )
    registry.add(
        sl.MetadataStructure(
            id="MSD_CORE",
            maintainer=AGENCY,
            version="1.0",
            name=istr("An MSD whose attribute takes its concept's codelist"),
            attributes=sl.ItemList(
                [
                    sl.MetadataAttribute(
                        id="GEO_NOTE",
                        concept=registry.ref(
                            sl.Concept.urn_for(agency="AG", scheme="CS_CORE", id="GEO_NOTE", version="1.0")
                        ),
                    )
                ]
            ),
        )
    )


@pytest.fixture
def core_client() -> Iterator[TestClient]:
    world: World = build_world(extra=_core_coded_msd)
    try:
        with TestClient(build_app(world)) as client:
            yield client
    finally:
        world.registry.close()


@pytest.mark.parametrize("references", ["children", "descendants", "all"])
def test_an_attribute_without_its_own_representation_inlines_its_concepts_codelist(
    core_client: TestClient, references: str
) -> None:
    resp = core_client.get("/structure/metadatastructure/AG/MSD_CORE/1.0", params={"references": references})

    assert resp.status_code == 200
    data = resp.json()["data"]
    attribute = data["metadataStructures"][0]["metadataStructureComponents"]["metadataAttributeList"][
        "metadataAttributes"
    ][0]
    assert "localRepresentation" not in attribute
    assert [c["id"] for c in data.get("conceptSchemes", [])] == ["CS_CORE"]
    assert [c["id"] for c in data.get("codelists", [])] == ["CL_GEO"]
