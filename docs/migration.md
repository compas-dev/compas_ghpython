# COMPAS 3 migration

This checkout targets Python 3.9+ and the COMPAS `remove-future` development
API. The migration was tested live in Grasshopper in Rhino 8.36. Core and bindings now advertise `3.0.0.dev0`, so local editable installs can use
normal dependency resolution. Install the core and binding checkouts together:

```sh
python -m pip install -e ../compas.remove-future-fix -e .
```

Grasshopper also needs the sibling Rhino checkout in the same install command.
Brep's non-Rhino provider is `compas_brep[occ]>=0.5.0.dev0`; it is pip-installable
and discovered through package metadata.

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

`tests/test_compas3.py` exercises all 32 concrete geometry/datastructure drawing
fixtures in the actual host. Running it outside the host skips those tests and
does not validate drawing. Run `pytest tests/test_compas3.py` inside the host's
Python runtime with the core and binding checkouts installed.

`invoke lint`, `invoke build`, `invoke docs`, and the remaining helper tests run
outside the host. Install the `dev` and `docs` extras for tooling. Legacy installer
filesystem tests operate only on temporary directories; no host installation
was changed by the migration checks.

## Remaining limitations

NURBS/Brep operations are provided by `compas_rhino`; its optional-operation
limitations also apply here. Tests validate returned RhinoCommon geometry in the
live Grasshopper-enabled runtime. They do not test every component asset or
visually inspect every Grasshopper preview style.
