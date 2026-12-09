# Learning pytest

Use the root Python 3.14 uv project for the standalone test examples. Select
`--group pytest-book` for the plugin and tox lessons. Run a specific chapter,
directory, or test file. The book includes expected failures and deliberate
collection and configuration examples.

| Lesson | Environment |
| --- | --- |
| [Cards for the early chapters](cards_proj/README.md) | Separate Python 3.14 uv environment. The Flit package installs the `cards` command used by the chapter tests. |
| [Chapter 11 Cards](ch11-tox/cards_proj/README.md) | Separate Python 3.14 uv environment or the chapter's isolated tox build. This is a second snapshot of the same distribution name. |
| Chapter 8 configuration alternatives | Reference examples showing equivalent config formats. The alternate `pyproject.toml` contains pytest settings only. |
| Chapter 12 scripts | Root environment for direct testing. Two local tox configurations reproduce the plain script and requirements-file variants. |
| [Chapter 13 debugging](ch13-debug/README.md) | Historical config excerpt. Run the debugger exercise against the chapter 11 Cards project. |
| [Chapter 15 pytest-skip-slow](ch15-writing-plugin/pytest_skip_slow/README.md) | Separate Python 3.14 uv environment or the plugin's isolated tox build. Installation enables the `pytest11` entry point. |

### Chapter 12 scripts

Use the respective lesson directory. The plain-script example launches
`python hello.py` in its working directory. The requirements variant installs
Typer from its local `requirements.txt` and uses `pytest.ini` for the `src` path.

```sh
# From ch12-scripts/script or ch12-scripts/requirements
uv run --locked --group pytest-book pytest
uv run --locked --group pytest-book tox -e py314
```

Python 3.9 and 3.10 were the original tox targets. The maintained lane uses Python
3.14 with pytest 9.0.3 or later. These lesson environments are created by tox and
need no uv project metadata or separate uv lock.

### Auditing the standalone packages

Run the lock and audit commands in each package directory. The root audit covers
the root environment. Each standalone uv lock targets Python 3.14 and includes the
package's test extra. Keep the generated locks local to each standalone exercise.
Tox builds its own environments, so their installed versions can differ from the
uv resolution.

The older Cards compatibility environments and the plugin's pytest 6.2.5/7.0.0
factors are historical. See the [Cards compatibility notes](ch11-tox/cards_proj/README.md)
and [plugin advisory](ch15-writing-plugin/pytest_skip_slow/README.md) before
reproducing those environments.
