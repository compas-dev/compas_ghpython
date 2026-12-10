# compas_ghpython

[![Made with COMPAS](https://compas.dev/badge.svg)](https://compas.dev/mission-control/#compas_ghpython)
[![build](https://github.com/compas-dev/compas_ghpython/actions/workflows/build.yml/badge.svg?branch=main)](https://github.com/compas-dev/compas_ghpython/actions/workflows/build.yml)
[![PyPI](https://img.shields.io/pypi/v/compas_ghpython.svg)](https://pypi.org/project/compas_ghpython/)
[![Python versions](https://img.shields.io/pypi/pyversions/compas_ghpython.svg)](https://pypi.org/project/compas_ghpython/)
[![pip downloads](https://img.shields.io/pypi/dm/compas_ghpython)](https://pypi.org/project/compas_ghpython/)
[![License](https://img.shields.io/github/license/compas-dev/compas_ghpython.svg)](LICENSE)

Grasshopper integration for the [COMPAS](https://compas.dev/) framework. It draws COMPAS scenes in Grasshopper components and provides the COMPAS Grasshopper components, distributed through the Rhino package manager as `compas`.

Until COMPAS 2, this package was part of the `compas` distribution. It now has
its own repository, with its Git history preserved; see [HISTORY.md](HISTORY.md).

## Installation

Install the COMPAS components from the Rhino package manager (search for
`compas`), or add this line at the top of a Grasshopper Python 3 component in
Rhino 8:

```python
# r: compas_ghpython
```

Outside Rhino:

```bash
pip install compas_ghpython
```

Requires COMPAS 3, `compas_rhino` 3 and Python 3.9 or newer. IronPython is not
supported.

See [Installation](https://compas.dev/compas_ghpython/latest/installation/) for details and
[Migration](https://compas.dev/compas_ghpython/latest/migration/) for what changed since COMPAS 2.

## Documentation

- [Documentation](https://compas.dev/compas_ghpython/)
- [Changelog](CHANGELOG.md)
- [COMPAS core](https://compas.dev/compas/)

## Questions and feedback

Ask questions on the [forum](https://forum.compas-framework.org/) and report
bugs on the [issue tracker](https://github.com/compas-dev/compas_ghpython/issues).

## Development

```bash
uv sync --group docs
uv run pytest
uv run ruff check .
uv run mkdocs serve
```

Host modules such as `Grasshopper`, `Rhino`, `System` and `ghpythonlib` come from Rhino; do not install unrelated packages with
these names as substitutes. See [CONTRIBUTING.md](CONTRIBUTING.md) for the
checks and the release process.

## License

MIT; see [LICENSE](LICENSE).
