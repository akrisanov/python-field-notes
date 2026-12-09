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

Use the root groups in place of historical installation commands in the notes. For example, select `examples` for `import attr`, `databases` for the SQL magic, and `profiling` for `%lprun`. Service-backed lessons still need their own service setup. The legacy Redis lessons use the older `aioredis.create_redis` API and need a separate historical environment.

The two Cards snapshots and the installable pytest plugin under `exercises/testing/learning-pytest/` have independent packaging. Run them in their own environments. Chapter 12 retains its local `requirements.txt` as part of the tox example. To use the root environment for that chapter, run this from the repository root.

```shell
uv run --locked --group pytest-book pytest exercises/testing/learning-pytest/ch12-scripts/requirements/tests
```

## Repository Structure

- `docs/`: repository navigation and learning-path docs
- `notes/tutorial/`: core Python notes from basics to advanced topics (functions, classes, generators, regex, testing, performance, serialization, concurrency)
- `notes/packages/`: package-focused examples (`numpy`, `matplotlib`, `sqlalchemy`, `logging`, `itertools`, and more)
- `notes/tips_and_tricks/`: concise practical examples and experiments
- `notes/frameworks/`: framework-related notes (for example, Django notebook)
- `exercises/coursera/`: solutions and materials from Coursera Python courses
- `exercises/books/python-workout/`: chapter-based Python Workout exercises
- `exercises/testing/learning-pytest/`: chapter-based pytest learning project
- `examples/async-and-io/learning-asyncio/`: async programming and networking examples
- `examples/databases/learning-sqlalchemy/`: SQLAlchemy querying and ORM examples
- `examples/assets/`: supporting scripts, fixtures, and tests for smaller exercises
- `examples/packagesample/`: a minimal Python package layout example
- `tooling/`: development environment notes (virtual environments, VS Code, docs)

## Using the Repository

### Learning path suggestion

1. Start with `notes/tutorial/00_intro.ipynb` and follow files in order.
2. Explore `notes/packages/` when you need targeted package examples.
3. Use `notes/tips_and_tricks/` for quick practical patterns.
4. Check `exercises/coursera/` for assignment-style practice.
5. Practice book-style tasks in `exercises/books/python-workout/`.
6. Practice testing-focused tasks in `exercises/testing/learning-pytest/`.
7. Explore async examples in `examples/async-and-io/learning-asyncio/`.
8. Explore SQLAlchemy examples in `examples/databases/learning-sqlalchemy/`.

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
