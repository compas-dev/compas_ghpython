"""Behavior tests to run inside the CAD host against COMPAS 3."""

import compas.geometry as g
import pytest
from compas.datastructures import Graph
from compas.datastructures import Mesh
from compas.datastructures import VolMesh
from compas.scene import Scene

pytest.importorskip("Rhino")


def specimens():
    points = [[0, 0, 0], [2, 0, 0], [2, 2, 0], [0, 2, 0]]
    return [
        g.Point(0, 0, 0),
        g.Vector(1, 0, 0),
        g.Frame.worldXY(),
        g.Plane.worldXY(),
        g.Line(points[0], points[1]),
        g.Polyline(points),
        g.Polygon(points),
        g.Pointcloud(points),
        g.Arc(1, 0, 1),
        g.Circle(1),
        g.Ellipse(2, 1),
        g.Bezier(points),
        g.LineCurve(points[0], points[1]),
        g.Hyperbola(2, 1),
        g.Parabola(1),
        g.Box(1),
        g.Sphere(1),
        g.Cone(1, 2),
        g.Cylinder(1, 2),
        g.Capsule(1, 2),
        g.Torus(2, 1),
        g.Polyhedron.from_platonicsolid(6),
        g.PolygonalSurface(points, [[0, 1, 2, 3]]),
        g.PlanarRegion(points),
        g.PlanarSurface(),
        g.SphericalSurface(1),
        g.CylindricalSurface(1),
        g.ConicalSurface(1, 2),
        g.ToroidalSurface(2, 1),
        Mesh.from_vertices_and_faces(points, [[0, 1, 2, 3]]),
        Graph.from_nodes_and_edges(points, [[0, 1], [1, 2]]),
        VolMesh.from_meshgrid(nx=1, ny=1, nz=1),
    ]


@pytest.mark.parametrize("item", specimens(), ids=lambda item: type(item).__name__)
def test_draw_compas3_geometry(item):
    before = item.__data__
    obj = Scene(context="Grasshopper").add(item)
    drawn = obj.draw()
    assert drawn
    assert item.__data__ == before


def test_parent_transform_changes_are_visible_on_redraw():
    scene = Scene(context="Grasshopper")
    parent = scene.add_group("parent")
    point = g.Point(0, 0, 0)
    obj = scene.add(point, parent=parent)
    for x in [2, 4]:
        parent.transformation = g.Translation.from_vector([x, 0, 0])
        drawn = obj.draw()
        location = drawn[0]
        assert [location.X, location.Y, location.Z] == pytest.approx([x, 0, 0])
    assert list(point) == [0, 0, 0]


def test_scene_detects_the_grasshopper_context_in_components(monkeypatch):
    import scriptcontext

    # Grasshopper components replace the Rhino document with a proxy document.
    monkeypatch.setattr(scriptcontext, "doc", object())
    assert Scene().context == "Grasshopper"


def test_default_color_keeps_the_grasshopper_preview():
    mesh = Mesh.from_meshgrid(dx=1, nx=2)
    drawn = Scene(context="Grasshopper").add(mesh).draw()
    assert drawn[0].VertexColors.Count == 0


@pytest.mark.parametrize("item", [Mesh.from_meshgrid(dx=1, nx=2), g.Polygon([[0, 0, 0], [1, 0, 0], [1, 1, 0]])], ids=lambda item: type(item).__name__)
def test_explicit_color_is_drawn_as_vertex_colors(item):
    drawn = Scene(context="Grasshopper").add(item, color=(0, 146, 210)).draw()
    assert drawn[0].VertexColors.Count == drawn[0].Vertices.Count
    assert drawn[0].VertexColors[0].B == 210
