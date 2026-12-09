# pytest_skip_slow

A pytest plugin to skip `@pytest.mark.slow` tests by default.
Include the slow tests with `--slow`.

## Building the package

From this directory, build the wheel through the Flit backend. The book's
`flit build` command demonstrates the same packaging step.

```shell
uv build --wheel --python 3.14
```

## Installing the package

Use a standalone Python 3.14 environment for the plugin. Installing it adds
its `pytest11` entry point to that environment's pytest runs.

```shell
uv lock --python 3.14
uv audit --locked
uv sync --locked --extra test --no-editable --python 3.14
```

To practice installing the wheel directly, use a fresh Python 3.14 virtual
environment with `uv pip install 'pytest>=9.0.3' dist/pytest_skip_slow-0.0.1-py3-none-any.whl`.

## Running tests

Run the packaged plugin's test suite or explore the default and opt-in behavior.

```shell
uv run --locked --extra test --no-editable tox -e py314
uv run --locked --extra test --no-editable pytest examples/test_slow.py
uv run --locked --extra test --no-editable pytest --slow examples/test_slow.py
```

The original pytest 6.2.5 and 7.0.0 compatibility factors are retained for
the chapter, and the wheel retains its original pytest requirement to support
those demonstrations. Both exact versions are affected by
[CVE-2025-71176](https://osv.dev/vulnerability/GHSA-6w46-j5rx-g56g).
Treat those factors as historical. The `test` extra and default tox lane select
pytest 9.0.3 or later on Python 3.14.

## Publishing the plugin

To publish your plugin, you can:

1. Push your plugin code to a Git repository and install from there.
    - For example: pip install git+https://github.com/okken/pytest-skip-slow
    - Note that you can list multiple git+https://... repositories in a requirements.txt file
      and as dependencies in tox.ini.

2. Copy the wheel, pytest_skip_slow-0.0.1-py3-none-any.whl, to a shared directory somewhere and install from there.
    – cp dist/*.whl path/to/my_packages/
    – pip install pytest-skip-slow --no-index --find-links=path/to/my_packages/

3. Publish to PyPI.
    - Check out the [Uploading the distribution archives section](https://packaging.python.org/tutorials/packaging-projects/#uploading-the-distribution-archives) in Python's documentation on packaging.
    - Also see the [Controlling package uploads](https://flit.readthedocs.io/en/latest/upload.html#controlling-package-uploads) section of the Flit documentation.
