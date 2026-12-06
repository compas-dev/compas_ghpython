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
