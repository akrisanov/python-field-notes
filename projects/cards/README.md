# Cards

A task-tracking CLI used by the [early pytest chapters](../../practice/books/learning-pytest/README.md).
This snapshot provides the installed `cards` command and the API those tests import.

Python 3.14 environment
-----------------------

From `projects/cards/`, resolve and audit the local lock, then install the
package and its test tools.

```sh
uv lock --python 3.14
uv audit --locked
uv sync --locked --extra test --no-editable --python 3.14
```

Use a temporary database for the CLI examples. Build the wheel with Flit through
uv after running the chapter tests.

```sh
export CARDS_DB_DIR="$(mktemp -d)"
uv run --locked --extra test --no-editable cards add "Read the fixture chapter"
uv run --locked --extra test --no-editable cards list
uv run --locked --extra test --no-editable pytest \
  ../../practice/books/learning-pytest/ch02-basics/test_card.py \
  ../../practice/books/learning-pytest/ch04-built-in-fixtures/test_version.py
uv build --wheel --python 3.14
```

The original TinyDB, Typer, and Rich pins preserve the chapter's CLI and output.
Typer 0.3.2 requires Click 7.1, so install this snapshot separately from the root
environment and the [chapter 11 snapshot](../cards-ch11/README.md). The wheel metadata retains the book's
historical Python range. The supported uv environment targets Python 3.14.

Usage
-----

The transcript below shows the original book session. Use the same `uv run`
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
