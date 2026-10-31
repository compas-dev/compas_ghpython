"""Point-cloud drawing in compas_ghpython."""

import Rhino
from compas.scene import GeometryObject
from compas_rhino.conversions import point_to_rhino
from compas_rhino.conversions import transformation_to_rhino

from .sceneobject import GHSceneObject


class PointcloudObject(GHSceneObject, GeometryObject):
    """Draw a COMPAS point cloud as a native Rhino point cloud."""

    def draw(self):
        """Draw the points and return the created host objects."""
        cloud = Rhino.Geometry.PointCloud([point_to_rhino(p) for p in self.geometry.points])
        cloud.Transform(transformation_to_rhino(self.worldtransformation))
        self._guids = [cloud]
        return self.guids
