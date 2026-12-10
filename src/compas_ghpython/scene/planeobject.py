from compas.geometry import Frame
from compas_rhino import conversions

from .sceneobject import GHSceneObject


class PlaneObject(GHSceneObject):
    """Scene object for drawing planes.

    Parameters
    ----------
    sceneobject : :class:`compas.scene.PlaneObject`
        The stable scene object to draw.

    Attributes
    ----------
    scale : float
        The half size of the drawn plane, taken from the ``size`` of the scene object.

    """

    def __init__(self, sceneobject):
        super().__init__(sceneobject)
        self.scale = sceneobject.size

    def draw(self):
        """Draw the frame.

        Returns
        -------
        list[:rhino:`Rhino.Geometry.Line`, :rhino:`Rhino.Geometry.Mesh`]
            List of created Rhino geometries.

        """
        frame = Frame.from_plane(self.item)
        normal = conversions.line_to_rhino([frame.to_world_coordinates([0, 0, 0]), frame.to_world_coordinates([0, 0, self.scale])])

        vertices = [
            frame.to_world_coordinates([-self.scale, -self.scale, 0]),
            frame.to_world_coordinates([self.scale, -self.scale, 0]),
            frame.to_world_coordinates([self.scale, self.scale, 0]),
            frame.to_world_coordinates([-self.scale, self.scale, 0]),
        ]
        faces = [[0, 1, 2, 3]]
        mesh = conversions.vertices_and_faces_to_rhino(vertices, faces)

        geometries = [normal, mesh]
        for geometry in geometries:
            geometry.Transform(conversions.transformation_to_rhino(self.worldtransformation))

        self._guids = geometries
        return self.guids
