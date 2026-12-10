# compas_ghpython

Grasshopper integration for the COMPAS framework.

Until COMPAS 2, this package was part of the `compas` distribution. It was
extracted with its Git history before its removal in `7e009ac0dd6`; see
[HISTORY.md](HISTORY.md) for provenance.

## Installation

In a Grasshopper Python 3 component in Rhino 8, add `# r: compas_ghpython` at
the top. Elsewhere:

```bash
pip install compas_ghpython
```

Requires COMPAS 3, `compas_rhino` 3 and Python 3.9+. IronPython is not
supported. See the [documentation](https://compas.dev/compas_ghpython/) and the
[migration notes](docs/migration.md) for what changed since COMPAS 2.

## Development

```bash
uv sync --group dev --group docs
uv run pytest
uv run ruff check .
uv run mkdocs serve
```

Host modules such as `Grasshopper`, `Rhino`, `System` and `ghpythonlib` come
from Rhino. Do not install unrelated packages with these names as substitutes.

## Repository layout

- `src/compas_ghpython`: original integration code and assets.
- `tests`: host-independent behavior checks and optional host smoke tests.
- `docs`: standalone MkDocs documentation.
- `archive/compas-docs`: host-specific documentation recovered from COMPAS.
- `provenance`: original blob inventory and original-to-filtered commit maps.

See [CONTRIBUTING.md](CONTRIBUTING.md) for checks and releases.

## License

MIT. The original COMPAS Association copyright notice is preserved in [LICENSE](LICENSE).
