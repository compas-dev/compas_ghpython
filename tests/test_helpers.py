from types import SimpleNamespace

import compas_ghpython


def test_component_identifier():
    component = SimpleNamespace(InstanceGuid="1234-abcd")
    assert compas_ghpython.create_id(component, "points") == "points_1234-abcd"


def test_component_identifiers_are_distinct():
    first = SimpleNamespace(InstanceGuid="first")
    second = SimpleNamespace(InstanceGuid="second")
    assert compas_ghpython.create_id(first, "mesh") != compas_ghpython.create_id(second, "mesh")
