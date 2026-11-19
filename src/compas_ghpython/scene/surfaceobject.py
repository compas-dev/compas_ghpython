from compas.scene import GeometryObject
from compas_rhino import conversions

from .sceneobject import GHSceneObject


class SurfaceObject(GHSceneObject, GeometryObject):
    """Scene object for drawing surfaces."""

    def draw(self):
        """Draw the surface.

        Returns
        -------
        list[:rhino:`Rhino.Geometry.Surface`]
            The created Rhino surfaces.

        """
        if hasattr(self.geometry, "native_surface"):
            geometry = conversions.surface_to_rhino(self.geometry)
        else:
            vertices, faces = self.geometry.to_tessellation().to_vertices_and_triangles()
            geometry = conversions.vertices_and_faces_to_rhino(vertices, faces)
        geometry.Transform(conversions.transformation_to_rhino(self.worldtransformation))

        self._guids = [geometry]
        return self.guids
