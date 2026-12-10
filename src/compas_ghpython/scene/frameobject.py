
from compas_rhino import conversions

from .sceneobject import GHSceneObject


class FrameObject(GHSceneObject):
    """Scene object for drawing frames.

    Parameters
    ----------
    sceneobject : :class:`compas.scene.FrameObject`
        The stable scene object to draw.

    Attributes
    ----------
    scale : float
        The length of the axes, taken from the ``size`` of the scene object.

    """

    def __init__(self, sceneobject):
        super().__init__(sceneobject)
        self.scale = sceneobject.size

    def draw(self):
        """Draw the frame.

        Returns
        -------
        list[:rhino:`Rhino.Geometry.Point3d`, :rhino:`Rhino.Geometry.Line`]
            List of created Rhino geometries.

        """
        geometries = []

        origin = self.geometry.point
        x = self.geometry.point + self.geometry.xaxis * self.scale
        y = self.geometry.point + self.geometry.yaxis * self.scale
        z = self.geometry.point + self.geometry.zaxis * self.scale

        # geometry.append(conversions.frame_to_rhino(self.geometry))
        geometries.append(conversions.point_to_rhino(self.geometry.point))
        geometries.append(conversions.line_to_rhino([origin, x]))
        geometries.append(conversions.line_to_rhino([origin, y]))
        geometries.append(conversions.line_to_rhino([origin, z]))

        for geometry in geometries:
            geometry.Transform(conversions.transformation_to_rhino(self.worldtransformation))

        self._guids = geometries
        return self.guids
