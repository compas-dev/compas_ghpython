"""
This package provides the ``"Grasshopper"`` scene context for visualising COMPAS objects in Grasshopper.
It registers ``draw`` and ``clear`` operations for the stable scene objects of
:mod:`compas.scene`. Drawing converts the item of each scene object to Rhino
geometry with a transient helper for its type.

"""
# ruff: noqa: F401

from compas.datastructures import Graph
from compas.datastructures import Mesh
from compas.datastructures import VolMesh
from compas.geometry import Box
from compas.geometry import Brep
from compas.geometry import Capsule
from compas.geometry import Circle
from compas.geometry import Cone
from compas.geometry import Curve
from compas.geometry import Cylinder
from compas.geometry import Ellipse
from compas.geometry import Frame
from compas.geometry import Line
from compas.geometry import PlanarRegion
from compas.geometry import Plane
from compas.geometry import Point
from compas.geometry import Pointcloud
from compas.geometry import Polygon
from compas.geometry import PolygonalSurface
from compas.geometry import Polyhedron
from compas.geometry import Polyline
from compas.geometry import Sphere
from compas.geometry import Surface
from compas.geometry import Torus
from compas.geometry import Vector
import inspect

from compas.scene import SceneObject
from compas.scene import register_scene_context_detector
from compas.scene import register_scene_operation

from .boxobject import BoxObject
from .brepobject import BrepObject
from .capsuleobject import CapsuleObject
from .circleobject import CircleObject
from .coneobject import ConeObject
from .curveobject import CurveObject
from .cylinderobject import CylinderObject
from .ellipseobject import EllipseObject
from .frameobject import FrameObject
from .graphobject import GraphObject
from .lineobject import LineObject
from .meshobject import MeshObject
from .planeobject import PlaneObject
from .pointcloudobject import PointcloudObject
from .pointobject import PointObject
from .polygonobject import PolygonObject
from .polyhedronobject import PolyhedronObject
from .polylineobject import PolylineObject
from .sceneobject import GHSceneObject
from .sphereobject import SphereObject
from .surfaceobject import SurfaceObject
from .torusobject import TorusObject
from .vectorobject import VectorObject
from .volmeshobject import VolMeshObject

HELPER_TYPES = {
    Box: BoxObject,
    Capsule: CapsuleObject,
    Circle: CircleObject,
    Cone: ConeObject,
    Curve: CurveObject,
    Cylinder: CylinderObject,
    Ellipse: EllipseObject,
    Frame: FrameObject,
    Line: LineObject,
    Mesh: MeshObject,
    Graph: GraphObject,
    Plane: PlaneObject,
    Pointcloud: PointcloudObject,
    Point: PointObject,
    Polygon: PolygonObject,
    PlanarRegion: PolyhedronObject,
    PolygonalSurface: PolyhedronObject,
    Polyhedron: PolyhedronObject,
    Polyline: PolylineObject,
    Sphere: SphereObject,
    Surface: SurfaceObject,
    Torus: TorusObject,
    Vector: VectorObject,
    VolMesh: VolMeshObject,
    Brep: BrepObject,
}


def draw(scene, sceneobject, runtime):
    """Convert a scene object to Rhino geometry for Grasshopper.

    Scene objects without an item, such as groups, draw nothing.

    Returns
    -------
    list
        The Rhino geometry.

    Raises
    ------
    TypeError
        If Grasshopper cannot draw the type of the item.

    """
    item = sceneobject.item
    if item is None:
        return []
    for item_type in inspect.getmro(type(item)):
        helper_type = HELPER_TYPES.get(item_type)
        if helper_type is not None:
            return helper_type(sceneobject).draw()
    raise TypeError("Grasshopper cannot draw items of type {}.".format(type(item).__name__))


def clear(scene, sceneobject, runtime, resources):
    """Release a drawn scene object. Grasshopper owns its output geometry, so there is nothing to delete."""


def is_running():
    """Return whether code runs inside a Grasshopper component."""
    import Rhino
    import scriptcontext

    return not isinstance(scriptcontext.doc, Rhino.RhinoDoc)


def register_scene_operations():
    """Register the draw and clear operations and the detector of the ``"Grasshopper"`` context."""
    register_scene_operation("Grasshopper", SceneObject, "draw", draw)
    register_scene_operation("Grasshopper", SceneObject, "clear", clear)
    register_scene_context_detector("Grasshopper", is_running)

__all__ = [
    "BoxObject",
    "BrepObject",
    "CapsuleObject",
    "CircleObject",
    "ConeObject",
    "CurveObject",
    "CylinderObject",
    "EllipseObject",
    "FrameObject",
    "GraphObject",
    "LineObject",
    "MeshObject",
    "PlaneObject",
    "PointcloudObject",
    "PointObject",
    "PolygonObject",
    "PolyhedronObject",
    "PolylineObject",
    "GHSceneObject",
    "SphereObject",
    "SurfaceObject",
    "TorusObject",
    "VectorObject",
    "VolMeshObject",
]
