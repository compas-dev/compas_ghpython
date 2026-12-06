"""Host-independent entry point for COMPAS plugin discovery."""

from compas.plugins import plugin


@plugin(category="factories", requires=["Rhino"])
def register_scene_operations():
    """Register the Grasshopper scene operations only when their host is available."""
    from compas_ghpython.scene import register_scene_operations as register_host

    register_host()
