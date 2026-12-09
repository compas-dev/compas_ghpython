import os
import sys

from invoke import Collection
from invoke import task


def run_python(ctx, arguments):
    ctx.run(f'"{sys.executable}" {arguments}')


@task
def test(ctx):
    """Run behavior tests."""
    run_python(ctx, "-m pytest")


@task
def lint(ctx):
    """Check maintained tooling and tests."""
    run_python(ctx, "-m ruff check .")
    run_python(ctx, "-m ruff format --check .")
    run_python(ctx, "-m compileall -q src")


@task(name="format")
def format_code(ctx):
    """Format maintained tooling and tests."""
    run_python(ctx, "-m ruff check --fix .")
    run_python(ctx, "-m ruff format .")


@task
def build(ctx):
    """Build and verify both distribution formats."""
    run_python(ctx, "-m build")
    run_python(ctx, "scripts/verify_distribution.py")
    run_python(ctx, "-m twine check dist/*")


@task
def docs(ctx):
    """Build standalone documentation."""
    run_python(ctx, "-m mkdocs build --strict")


@task(
    help={
        "gh_components_dir": "Directory containing the built .ghuser files.",
        "version": "Package version; defaults to the current version.",
    }
)
def yakerize(ctx, gh_components_dir="dist/ghuser", version=None):
    """Create the Rhino 8 Yak package of the Grasshopper user objects in dist/yak_package."""
    from compas_invocations2 import grasshopper

    grasshopper.yakerize(ctx, gh_components_dir=gh_components_dir, version=version, target_rhino="rh8")


@task(help={"yak_file": "Path to the .yak file.", "test_server": "Publish to the Yak test server."})
def publish_yak(ctx, yak_file, test_server=False):
    """Publish a Yak package. Reads the token from YAK_TOKEN."""
    from compas_invocations2 import grasshopper

    grasshopper.publish_yak(ctx, yak_file=yak_file, test_server=test_server)


ns = Collection(test, lint, format_code, build, docs, yakerize, publish_yak)
ns.configure(
    {
        "base_folder": os.path.dirname(os.path.abspath(__file__)),
        "yak": {
            "manifest_path": "src/compas_ghpython/yak_template/manifest.yml",
            "logo_path": "src/compas_ghpython/yak_template/icon.png",
        },
    }
)
