# Deferred migration work

## Release and installation

- Validate clean host installations and upgrades through Rhino 8's package
  manager, and the packaged assets.
- Validate additional host versions with Python 3.9+.

## Remaining API and documentation work

- Expand the operation-level backend tests beyond the cases in
  `tests/test_compas3.py`; see [migration notes](docs/migration.md) for gaps.
- Migrate the archived Sphinx guides to the docs, and add docstrings to the undocumented API.
- Expand Ruff coverage to restored sources as they are modernized.
- Retire the IronPython components in `components/`; only the CPython ones in
  `components_cpython/` are built and published.
- Exercise real Grasshopper definitions and the preview lifecycle.
