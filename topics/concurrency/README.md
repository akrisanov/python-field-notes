# Concurrency and networking

- [Threading and multiprocessing](18_threading_and_multiprocessing.ipynb) covers threads, synchronization, processes, and interprocess communication.
- [Futures](concurrent_futures.py), [executor mapping](concurrent_futures_map.py), and [executor submission](concurrent_futures_submit.py) show how threads return results.
- [Learning asyncio](learning-asyncio/README.md) contains event-loop, socket, HTTP, ZeroMQ, and PostgreSQL examples. Start with its run instructions for the `async` group and service prerequisites.

In the submission example, `Future[T]` describes what `result()` returns.
Both inputs to the conversion contain integers, and true division still
returns a `float`. Python's type hints describe that contract without enforcing
it at runtime.

The [process target](../../practice/coursera/course1-diving-in-python/week5/examples/multiproc.py)
and [Process subclass](../../practice/coursera/course1-diving-in-python/week5/examples/multiproc2.py)
are script examples with guarded entry points. Use those scripts to try process
startup on Python 3.14. Process targets defined interactively in the notebook
may be unavailable to a spawned child. On macOS and Windows the default is
`spawn`. On Linux Python 3.14 defaults to `forkserver` when available.

The asyncio README identifies historical examples that rely on older APIs.
