# COMPAS 3 migration

`compas_ghpython` 3 works with COMPAS 3, `compas_rhino` 3 and Python 3.9+. It
was tested in Grasshopper in Rhino 8.36.

## Changes

- Lightweight `compas.plugins` package entry points replace package scanning.
- `compas_ghpython` registers `draw` and `clear` operations for the
  `"Grasshopper"` context instead of Grasshopper-specific scene-object classes.
  Scene objects keep their core types, and the classes in
  `compas_ghpython.scene` are transient conversion helpers.
- Scene objects no longer accept Grasshopper-specific options such as
  `disjoint` or `domain`.
- `Pointcloud`, `PlanarRegion`, and `PolygonalSurface` can be drawn.
- Analytic surfaces draw through sampled meshes; native Rhino NURBS surfaces
  remain native in Rhino and Grasshopper.
- Unbounded Hyperbola/Parabola visualization samples parameter range `[-1, 1]`.
- `Scene()` selects the `"Grasshopper"` context inside Grasshopper components
  and the `"Rhino"` context in Rhino scripts, as in COMPAS 2. Pass
  `Scene(context="Grasshopper")` or `scene.draw(context="Grasshopper")` to
  choose it explicitly.

## Validation

`tests/test_compas3.py` exercises all 32 concrete geometry and datastructure
drawing fixtures in Grasshopper. Outside Grasshopper these tests skip, so CI
does not validate drawing. Run `pytest tests/test_compas3.py` with Rhino's
Python to check it.

## Remaining limitations

NURBS/Brep operations are provided by `compas_rhino`; its optional-operation
limitations also apply here. Tests validate returned RhinoCommon geometry in the
live Grasshopper-enabled runtime. They do not test every component asset or
visually inspect every Grasshopper preview style.
