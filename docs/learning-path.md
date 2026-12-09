# Learning paths

Choose a route based on what you want to refresh. Run notebooks from their
own directories. See the [group guide](index.md#dependency-groups) for setup.

## Refreshing core Python knowledge

1. Review [functions](../topics/language/01_functions.ipynb), [containers and collections](../topics/language/04_container_datatypes_and_collections.ipynb), and [slicing](../topics/language/08_slicing.ipynb).
2. Work through [classes](../topics/language/05_classes.ipynb), [iterators and generators](../topics/language/07_iterators_generators_itertools.ipynb), and [strings, bytes, and files](../topics/text-and-io/03_strings_bytes_files_io.ipynb).
3. Practice with [Python Workout chapters 2 and 3](../practice/books/python-workout/README.md) or the first two weeks of [Diving in Python](../practice/coursera/course1-diving-in-python/).

## Advanced Python and software engineering

1. Study [decorators](../topics/language/02_decorators.ipynb), [slots and dataclasses](../topics/language/05_slots_namedtuples_and_data_classes.ipynb), and [context managers](../topics/text-and-io/06_context_managers.ipynb).
2. Explore [imports and module execution](../topics/modules-and-packages/README.md), then look beneath the source with [ASTs](../topics/debugging-and-performance/ast.ipynb) and [bytecode](../topics/debugging-and-performance/15_bytecode.ipynb).
3. Build the [Cards wheel](../projects/cards/README.md) and run its installed command.

## Concurrency, networking, and performance

1. Compare [threads and processes](../topics/concurrency/18_threading_and_multiprocessing.ipynb) and [futures](../topics/concurrency/README.md).
2. Run the asyncio hello-world example, then study the HTTP and socket examples in [Learning asyncio](../topics/concurrency/learning-asyncio/README.md). Select the `async` group for the HTTP example and consult the notes before running older or service-backed examples.
3. Measure the example in the [performance notebook](../topics/debugging-and-performance/13_speed_up_python_code_example.ipynb), then read about [memoization](../topics/language/17_memoization.ipynb). The `profiling` group supplies `line_profiler`.

## Testing and reliability

1. Compare doctest, unittest, and pytest in the [testing notebook](../topics/testing/10_testing.ipynb). Follow with [mocking](../topics/testing/mock.ipynb) and [error handling](../topics/text-and-io/06_error_handling.ipynb).
2. Work through fixtures, parametrization, and markers in [Learning pytest](../practice/books/learning-pytest/README.md) before trying its mock and tox chapters.
3. Install [pytest-skip-slow](../projects/pytest-skip-slow/README.md) in its own environment and compare the default run with `--slow`. Use [logging and pdb](../topics/debugging-and-performance/README.md) to investigate failures.

## Data-oriented Python

1. Select the `data` group and start with [NumPy](../topics/data-analysis/numpy.ipynb) and [Matplotlib](../topics/data-analysis/matplotlib.ipynb).
2. Read the [pandas and pyjanitor example](../topics/language/method_chaining/pandas_pyjanitor.py) and compare the two method chains.
3. Work through [SQLite and DB-API](../topics/databases/dbapi.ipynb), then study the [SQL and SQLAlchemy examples](../topics/databases/README.md). Read their database and version requirements before executing them.

## Numbered Python tutorial

Follow the original notebook numbers across the topic directories. Run each
notebook from its own directory.

| Lesson | Notebook |
| --- | --- |
| 00 | [Introduction](../topics/language/00_intro.ipynb) and [naming](../topics/language/00_naming.ipynb) |
| 01 | [Functions](../topics/language/01_functions.ipynb) |
| 02 | [Decorators](../topics/language/02_decorators.ipynb) |
| 03 | [Strings, bytes, and file I/O](../topics/text-and-io/03_strings_bytes_files_io.ipynb) |
| 04 | [Containers and collections](../topics/language/04_container_datatypes_and_collections.ipynb) |
| 05 | [Classes](../topics/language/05_classes.ipynb) and [slots, named tuples, and dataclasses](../topics/language/05_slots_namedtuples_and_data_classes.ipynb) |
| 06 | [Context managers](../topics/text-and-io/06_context_managers.ipynb) and [error handling](../topics/text-and-io/06_error_handling.ipynb) |
| 07 | [Iterators, generators, and itertools](../topics/language/07_iterators_generators_itertools.ipynb) |
| 08 | [Slicing](../topics/language/08_slicing.ipynb) |
| 09 | [Modules, packages, and imports](../topics/modules-and-packages/09_modules_packages_import.ipynb) |
| 10 | [Testing](../topics/testing/10_testing.ipynb) with the [pytest companion guide](../topics/testing/10_pytest.md) |
| 11 | [Unicode](../topics/text-and-io/11_unicode.ipynb) |
| 12 | [Regular expressions](../topics/text-and-io/12_regex.ipynb) |
| 13 | [Speeding up Python code](../topics/debugging-and-performance/13_speed_up_python_code_example.ipynb) |
| 14 | [Object serialization](../topics/text-and-io/14_objects_serialization.ipynb) |
| 15 | [Bytecode](../topics/debugging-and-performance/15_bytecode.ipynb) |
| 16 | [Functional programming](../topics/language/16_elements_of_functional_programming.ipynb) |
| 17 | [Memoization](../topics/language/17_memoization.ipynb) |
| 18 | [Threading and multiprocessing](../topics/concurrency/18_threading_and_multiprocessing.ipynb) |
