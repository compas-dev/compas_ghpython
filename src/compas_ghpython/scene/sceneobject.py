from compas.colors import Color


def preview_color(color):
    """Return the color to bake into Grasshopper geometry.

    COMPAS gives every scene object white unless another color is set. Geometry
    with vertex colors shows them instead of the Grasshopper preview, so white
    is left out: the geometry previews like any other, with the selection
    highlight and Custom Preview. Use a color close to white to bake white.

    Parameters
    ----------
    color : :class:`compas.colors.Color` | None
        The color of the scene object or of one of its components.

    Returns
    -------
    :class:`compas.colors.Color` | None
        The color, or None for the default.

    """
    if color is None or color == Color.white():
        return None
    return color


class GHSceneObject:
    """Transient helper converting a stable scene object to Rhino geometry for Grasshopper.

    Attribute reads that the helper does not define, such as `item`, `color`,
    or `worldtransformation`, resolve on the stable scene object.

    Parameters
    ----------
    sceneobject : :class:`compas.scene.SceneObject`
        The stable scene object to draw.

    Attributes
    ----------
    sceneobject : :class:`compas.scene.SceneObject`
        The stable scene object to draw.
    guids : list
        The Rhino geometry created by the last draw.

    """

    def __init__(self, sceneobject):
        self.sceneobject = sceneobject
        self._guids = []

    def __getattr__(self, name):
        if name == "sceneobject":
            raise AttributeError(name)
        return getattr(self.sceneobject, name)

    @property
    def guids(self):
        return self._guids
