# Cards for the tox chapter

The [chapter 11 snapshot](../../practice/books/learning-pytest/ch11-tox/README.md)
adds an API and CLI test suite, tox configurations, and a CI example.

Python 3.14 environment
-----------------------

From `projects/cards-ch11/`, resolve and audit the standalone lock, then install
this snapshot and its test tools.

```sh
uv lock --python 3.14
uv audit --locked
uv sync --locked --extra test --no-editable --python 3.14
```

Run the installed CLI and tests in the uv environment. The tox command builds
and installs the package again in an isolated Python 3.14 environment.

```sh
export CARDS_DB_DIR="$(mktemp -d)"
uv run --locked --extra test --no-editable cards version
uv run --locked --extra test --no-editable pytest
uv build --wheel --python 3.14
uv run --locked --extra test --no-editable tox -e py314
```

Run the chapter's argument-forwarding example from the same directory.

```sh
uv run --locked --extra test --no-editable tox -c tox_posargs.ini.ini -e py314 -- -k test_version --no-cov
```

The original TinyDB, Typer, and Rich pins are part of the chapter snapshot.
Typer 0.3.2 brings in Click 7.1. Use a separate environment for each Cards snapshot.

The wheel metadata and the older coverage configurations, Python 3.7–3.10 tox
matrix, and CI example preserve the book's compatibility lessons. Those older
environments are historical. The broad pre-migration uv resolutions included
vulnerable older versions of filelock, Pygments, pytest, virtualenv, and zipp.
The separately audited 3.14 uv environment uses the current compatible releases
of those tools.

Usage
-----

The transcript below shows the original CLI session. Use the same `uv run`
prefix as above for its commands.

    $ cards add a todo

    $ cards add -o Brian another task

    $ cards list
         ╷       ╷       ╷
      ID │ state │ owner │ summary
    ╺━━━━┿━━━━━━━┿━━━━━━━┿━━━━━━━━━━━━━━╸
      1  │ todo  │       │ a todo
      2  │ todo  │ Brian │ another task
         ╵       ╵       ╵

    $ cards update 1 -o Brian

    $ cards finish 1

    $ cards
      ID │ state │ owner │ summary
    ╺━━━━┿━━━━━━━┿━━━━━━━┿━━━━━━━━━━━━━━╸
      1  │ done  │ Brian │ a todo
      2  │ todo  │ Brian │ another task
         ╵       ╵       ╵

    $ cards delete 1

    $ cards
      ID │ state │ owner │ summary
    ╺━━━━┿━━━━━━━┿━━━━━━━┿━━━━━━━━━━━━━━╸
      2  │ todo  │ Brian │ another task
         ╵       ╵       ╵

    $ cards --help
    Usage: cards [OPTIONS] COMMAND [ARGS]...

      Cards is a small command line task tracking application.

    Options:
      --help  Show this message and exit.

    Commands:
      add      Add a card to db.
      config   List the path to the Cards db.
      count    Return number of cards in db.
      delete   Remove card in db with given id.
      finish   Set a card state to 'done'.
      list     List cards in db.
      start    Set a card state to 'in prog'.
      update   Modify a card in db with given id with new info.
      version  Return version of cards application
