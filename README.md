# Python Field Notes

Personal learning notes, examples, and exercises for Python.

This repository combines:

- notebook-based study materials
- practical code snippets for standard library and third-party packages
- selected assignments from the Coursera course "Diving in Python"
- small experiments and utilities

## Quick Start

Use Python 3.14 and [uv](https://docs.astral.sh/uv/). From the repository root, install the locked development and notebook groups and launch JupyterLab.

```shell
uv sync --locked
uv run --locked jupyter lab
```

Select additional groups for the lesson you want to run. For example, the plotting and SQL notebooks can share one JupyterLab session.

```shell
uv run --locked --group data --group databases jupyter lab
```

| Group | Lessons and tools |
| --- | --- |
| `dev` | pytest, Hypothesis, Ruff, Black, and ty. Also covers Python Workout tooling. |
| `notebooks` | JupyterLab, IPython, kernel, and notebook tooling. |
| `examples` | attrs, dates, functional helpers, and the HTTP weather example. |
| `data` | NumPy, pandas, Matplotlib, and pyjanitor. |
| `async` | Async HTTP, HTML parsing, queues, ZeroMQ, and PostgreSQL examples. |
| `databases` | SQLAlchemy, the PostgreSQL driver, and JupySQL for `%load_ext sql`. |
| `pytest-book` | pytest plugins, CLI helpers, tox, and Flit for the testing chapters. |
| `profiling` | `line_profiler` for the performance notebook. |
| `web` | Django for the framework notes. |
| `graphics` | Zelle's `graphics.py` and the Python 3.14-compatible `pygame-ce` provider of `import pygame`. |

Use the root groups in place of historical installation commands in the notes. For example, select `examples` for `import attr`, `databases` for the SQL magic, and `profiling` for `%lprun`.

See the run instructions for [Python Workout](practice/books/python-workout/README.md),
[Coursera](practice/coursera/README.md), [asyncio and networking](topics/concurrency/learning-asyncio/README.md),
and [the pytest book](practice/books/learning-pytest/README.md). The pytest book lists the three
installable projects and their separate Python 3.14 environments.

## Repository Structure

- [topics/](topics/) holds reference notes, notebooks, and examples by subject.
- [practice/](practice/) holds books and courses in their original chapter and assignment order.
- [projects/](projects/) holds the two installable Cards snapshots and the pytest plugin.
- [tooling/](tooling/README.md) holds development environment, VS Code, and documentation notes.
- [docs/](docs/index.md) provides the topic index and ordered learning path.

## Using the Repository

### Learning path suggestion

Follow the [learning path](docs/learning-path.md) for the numbered tutorial.
Run notebook cells from the notebook's own directory so sibling scripts and
fixtures resolve correctly.

### Working in VS Code REPL

Open the command palette and run:

- `Python: Start REPL`

Then inspect built-in docs, for example:

```pycon
>>> help(str)
>>> help(str.upper)
```

If you use uv, you can also start IPython with:

```shell
uv run ipython
```

## References

### The history of Python

- [Guido van Rossum: The Early Years of Python](https://youtu.be/xLVxoz-mQFs)
- [Guido van Rossum: The Modern Era of Python](https://youtu.be/rTTFh7HOlC0)
- [Guido van Rossum: BDFL Python 3 retrospective](https://youtu.be/Oiw23yfqQy8)

### Selected PEPs

- [PEP 257 -- Docstring Conventions](https://www.python.org/dev/peps/pep-0257/)
- [PEP 440 -- Version Identification and Dependency Specification](https://www.python.org/dev/peps/pep-0440/)

## License

Copyright (C) 2019-2026 Andrey Krisanov.

Licensed under the MIT License. See `LICENSE` for details.
