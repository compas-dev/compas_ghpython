
from compas_rhino import conversions

from .sceneobject import GHSceneObject
from .sceneobject import preview_color


class PolyhedronObject(GHSceneObject):
    """Scene object for drawing polyhedron shapes."""

    def draw(self):
        """Draw the polyhedron associated with the scene object.

        Returns
        -------
        list[:rhino:`Rhino.Geometry.Mesh`]
            List of created Rhino mesh.

        """
        color = preview_color(self.surfacecolor)
        # Polyhedra and polygonal surfaces convert directly; planar regions through their polygonal surface.
        polygonal = self.geometry if hasattr(self.geometry, "to_vertices_and_faces") else self.geometry.to_polygonal_surface()
        vertices, faces = polygonal.to_vertices_and_faces()

        geometry = conversions.vertices_and_faces_to_rhino(vertices, faces, color=color)
        geometry.Transform(conversions.transformation_to_rhino(self.worldtransformation))

        self._guids = [geometry]
        return self.guids
