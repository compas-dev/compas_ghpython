"""Host-independent entry point for COMPAS plugin discovery."""

from compas.plugins import plugin


@plugin(category="factories", requires=["Rhino"])
def register_scene_objects():
    """Register scene objects only when their host is available."""
    from compas_ghpython.scene import register_scene_objects as register_host

    register_host()
