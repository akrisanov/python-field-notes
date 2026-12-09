# Documentation index

- [Repository overview and quick start](../README.md)
- [Learning paths](learning-path.md)
- [Tooling and editor setup](../tooling/README.md)

## Topics

| Topic | Material |
| --- | --- |
| [Language](../topics/language/README.md) | Core language, object model, collections, and functional idioms |
| [Text and I/O](../topics/text-and-io/README.md) | File handling, Unicode, regex, exceptions, and serialization |
| [Modules and packages](../topics/modules-and-packages/README.md) | Imports, module execution, and a sample package |
| [Testing](../topics/testing/README.md) | Tests, mocks, and deliberate failure demonstrations |
| [Debugging and performance](../topics/debugging-and-performance/README.md) | Profiling, bytecode, ASTs, logging, and pdb |
| [Concurrency and networking](../topics/concurrency/README.md) | Threads, processes, futures, and the asyncio book examples |
| [Databases](../topics/databases/README.md) | DB-API, SQL magic, and SQLAlchemy |
| Data analysis | [NumPy](../topics/data-analysis/numpy.ipynb), [Matplotlib](../topics/data-analysis/matplotlib.ipynb), and [pandas and pyjanitor chaining](../topics/language/method_chaining/pandas_pyjanitor.py) |
| Web | [Django ORM notes](../topics/web/django.ipynb) use Django 2.2 references and assume a configured Django project |

## Practice and projects

- [Python Workout](../practice/books/python-workout/README.md), [Learning pytest](../practice/books/learning-pytest/README.md), and [Coursera](../practice/coursera/README.md)
- [Cards for the early pytest chapters](../projects/cards/README.md), [Cards for the tox chapter](../projects/cards-ch11/README.md), and [pytest-skip-slow](../projects/pytest-skip-slow/README.md)

## Dependency groups

Select groups with `uv sync --locked --group NAME` or
`uv run --locked --group NAME COMMAND`. Repeat `--group` to combine groups.
The [root manifest](../pyproject.toml) defines these groups.

| Group | Use |
| --- | --- |
| `dev` (default) | pytest, Hypothesis, Ruff, Black, and ty |
| `notebooks` (default) | JupyterLab, IPython, kernels, and notebook tooling |
| `examples` | attrs, dates, functional helpers, and the historical weather client |
| `data` | NumPy, pandas, Matplotlib, and pyjanitor |
| `async` | Async HTTP, HTML parsing, queues, ZeroMQ, and asyncpg |
| `databases` | SQLAlchemy, the PostgreSQL driver, and JupySQL |
| `pytest-book` | Pytest plugins, tox, Flit, and CLI helpers |
| `profiling` | `line_profiler` for the performance notebook |
| `web` | Django for the framework notes |
| `graphics` | Zelle's graphics library and the pygame compatibility package used in Coursera |

## References

- Guido van Rossum on [Python's early years](https://youtu.be/xLVxoz-mQFs), [the modern era](https://youtu.be/rTTFh7HOlC0), and [his BDFL retrospective](https://youtu.be/Oiw23yfqQy8)
- [PEP 257 on docstrings](https://www.python.org/dev/peps/pep-0257/) and [PEP 440 on version identifiers and dependency specifiers](https://www.python.org/dev/peps/pep-0440/)
