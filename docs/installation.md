# Installation

`compas_ghpython` requires Python 3.9+, COMPAS 3 and `compas_rhino` 3.

## In Grasshopper

Add a requirements comment at the top of a Grasshopper Python 3 component in
Rhino 8:

```python
# r: compas_ghpython
```

Rhino installs the package and its dependencies, including `compas` and
`compas_rhino`, from PyPI the first time the component runs. IronPython
components are not supported.

## Outside Grasshopper

```bash
pip install compas_ghpython
```

The Grasshopper-specific modules import `Grasshopper`, `Rhino` and
`ghpythonlib`, which only exist inside Rhino. Do not install unrelated packages
with these names as substitutes.

## Development

```bash
git clone https://github.com/compas-dev/compas_ghpython.git
cd compas_ghpython
uv sync --group dev --group docs
uv run pytest
uv run mkdocs serve
```

Tests that need Grasshopper skip outside it. Run `tests/test_compas3.py`
inside Grasshopper to check drawing integration.
