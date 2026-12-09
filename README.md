# Python Field Notes

A personal Python knowledge base for continuous learning, practical experimentation,
and refreshing advanced engineering skills.

## Quick start

Use Python 3.14 and [uv](https://docs.astral.sh/uv/getting-started/installation/).
If you need the interpreter, run `uv python install 3.14`. Run the following
commands from the repository root.

```sh
uv sync --locked
uv run --locked jupyter lab
```

Open a notebook in JupyterLab. Run it from its own directory so sibling scripts
and fixtures resolve. To start JupyterLab with the plotting and SQL groups, run
`uv run --locked --group data --group databases jupyter lab`.

The default groups are `dev` and `notebooks`. Use `uv sync --locked --group data`
to install one additional group or `uv sync --locked --all-groups` to install all
root groups. For individual commands, add `--group` to `uv run` as needed. See
the [group guide](docs/index.md#dependency-groups) for the available groups.

## Topics

| Topic | Start here |
| --- | --- |
| [Language](topics/language/README.md) | Functions, classes, collections, and iteration |
| [Text and I/O](topics/text-and-io/README.md) | Bytes, Unicode, file handling, and serialization |
| [Modules and packages](topics/modules-and-packages/README.md) | Imports, package layout, and entry points |
| [Testing](topics/testing/README.md) | Doctest, unittest, pytest, mocking, and property tests |
| [Debugging and performance](topics/debugging-and-performance/README.md) | Logging, pdb, profiling, ASTs, and bytecode |
| [Concurrency and networking](topics/concurrency/README.md) | Threads, processes, futures, asyncio, and sockets |
| [Databases](topics/databases/README.md) | SQLite, SQL, SQLAlchemy, and PostgreSQL examples |
| Data analysis | [NumPy](topics/data-analysis/numpy.ipynb), [Matplotlib](topics/data-analysis/matplotlib.ipynb), and [pandas with pyjanitor](topics/language/method_chaining/pandas_pyjanitor.py) |
| Web | [Django notes](topics/web/django.ipynb) on raw SQL, model methods, and signals |

Choose a route in the [learning path](docs/learning-path.md) or browse the
[documentation index](docs/index.md).

## Practice and projects

Work through [Python Workout](practice/books/python-workout/README.md),
[Learning pytest](practice/books/learning-pytest/README.md), or
[Coursera](practice/coursera/README.md) in the original chapter or assignment order.
The installable [Cards](projects/cards/README.md),
[Cards for the tox chapter](projects/cards-ch11/README.md), and
[pytest-skip-slow](projects/pytest-skip-slow/README.md) projects each use their
own environment. Follow their READMEs to build and test them.

Run individual scripts and selected tests from the repository root.

```sh
uv run --locked python topics/modules-and-packages/useful_exec.py
uv run --locked pytest practice/books/learning-pytest/ch01-basics/test_one.py
```

Run examples that open sibling files from their own directories. Some historical
lessons preserve older APIs, service assumptions, or deliberate test failures.
Use the lesson notes to choose what to run. In particular, Coursera's
`test_server.py` starts a socket server, so give pytest an explicit path.

## Dependency maintenance

From the repository root, refresh resolved versions within the manifest
constraints, review the lockfile diff, then sync and audit.

```sh
uv lock --upgrade
git diff -- uv.lock
uv sync --locked --all-groups
uv audit --locked
```

Use `uv lock --check` to check lockfile consistency. Run the audit separately
inside each standalone project after generating its local lock.

## License

Copyright (C) 2019-2026 Andrey Krisanov. See the [MIT license](LICENSE).
