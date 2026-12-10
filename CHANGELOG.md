# Changelog

## Unreleased

### Added

### Changed

- Rewrite the README with current installation and documentation links, and badges for COMPAS Mission Control, the build, PyPI, Python versions, downloads and the license.

### Removed


## [3.0.0] 2026-12-10

- Remove `get_grasshopper_managedplugin_path`, `get_grasshopper_library_path`, `get_grasshopper_userobjects_path` and `fetch_ghio_lib`, which served the removed installers and IronPython component builds, and relied on the Rhino path helpers removed from `compas_rhino`.
- Remove the IronPython Grasshopper components in `compas_ghpython.components`, with their `install_userobjects` and `uninstall_userobjects` helpers, and the `compas_ghpython.install` and `compas_ghpython.uninstall` hooks, which COMPAS 3 no longer loads. The CPython components in `components_cpython` replace them, through the Yak package.
- Build the Rhino 8 CPython Grasshopper user objects and their Yak package in CI. Releases attach both to the GitHub release and publish the package to Yak; the `yak` workflow also publishes a tag to the Yak test server. The IronPython components are no longer built.
- Require `compas_ghpython` instead of `compas>=2.14.1` in the headers of the CPython Grasshopper components, so Rhino installs the COMPAS 3 packages. Releases bump the minimum version in the headers.
- Leave meshes, polygons, polyhedra and volmeshes uncolored unless the scene object has a color other than the default white, so they show the Grasshopper preview instead of flat white vertex colors.
- Remove `compas_ghpython.__all_plugins__`, which COMPAS 3 no longer reads. Plugins are registered through the `compas.plugins` entry points.
- Update the end year of the copyright in `LICENSE` to 2026.
- Rewrite the installation, development and release instructions for the PyPI package and uv, and drop the pre-release development notes and versions.
- Build the docs with MkDocs Material, an API reference from the docstrings, and versions deployed with mike, with the COMPAS logo, favicon and version selector of the COMPAS docs.
- Fix the documented parameters of `create_id`, `MeshObject.draw` and `PolyhedronObject.draw`.
- Declare `__all__` in `compas_ghpython.scene`, listing the names it re-exports. Star imports now import only those names.
- Run CI and releases with `compas-actions` v2: lint, tests on Python 3.9 to 3.14, and distribution checks on every pull request; release pull requests from the `prepare release` workflow; publishing to PyPI with trusted publishing, a GitHub release and versioned docs when a release pull request merges.
- Manage the project with uv: dependency groups replace the `dev` and `docs` extras. The version is read from `compas_ghpython.__version__` and bumped with bump-my-version, starting from `2.15.0`, the version the extracted code reported. Require `compas_rhino>=3,<4`.
- Register a detector for the `"Grasshopper"` context, so `Scene()` selects it inside Grasshopper components again, while Rhino scripts get `"Rhino"`.
- Draw scenes through `draw` and `clear` operations of the `"Grasshopper"` context, for the stable scene objects of COMPAS core. The classes in `compas_ghpython.scene` become transient conversion helpers, and scene objects no longer take the `disjoint` or `domain` options.
- Draw analytic surfaces from their tessellation and planar regions from their polygonal surface, using the current core conversions.
- Migrate plugin discovery and scene drawing to the COMPAS 3 development API.
- Add PlanarRegion and PolygonalSurface visualization and host regression tests.

- Extract `compas_ghpython` into an independent repository with filtered Git history.
- Restore all package sources and assets from COMPAS `6fb509e1f1a`.
- Add packaging, CI, release scaffolding, development tasks, and documentation.

## Historical changes

The recovered code reports version `2.15.0`. Earlier package changes are retained
in Git history. This repository has not made a standalone release.
