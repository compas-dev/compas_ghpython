import importlib

import pytest


def test_host_integration_imports():
    pytest.importorskip("Grasshopper")
    importlib.import_module("compas_ghpython.scene")
