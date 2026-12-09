# Coursera exercises

Use the root Python 3.14 uv project and follow each course's week and assignment
order. Use the assignment directory when an example opens a local fixture or writes
a file. For example, from this directory:

```sh
uv run --locked python course1-diving-in-python/week1/assignment1/solution.py 12345
(cd course1-diving-in-python/week3/assignment2 && uv run --locked python solution.py)
```

| Lesson | Environment and prerequisites |
| --- | --- |
| Diving in Python assignments | Most use the standard library. Run the scripts individually. Week 5's `test_server.py` is a local socket server for the metrics client and waits for a connection at import time. |
| Week 2 weather example | The root `examples` group provides Requests and python-dateutil. The client can be imported. Live forecasts are unsupported because [MetaWeather was discontinued](https://github.com/public-apis/public-apis/issues/6051). |
| Week 5 concurrency and week 6 metrics server | Scripts using `asyncio.coroutine`, implicit event loops, or stream `loop=` arguments are historical. The [process target](course1-diving-in-python/week5/examples/multiproc.py) and [Process subclass](course1-diving-in-python/week5/examples/multiproc2.py) use safe script entry points. Lessons that call `os.fork()` still require a platform that supports it. |
| OOP graphics | The root `graphics` group provides Zelle's `graphics.py` for week 1 and `pygame-ce` for the week 2 screensavers. Running either GUI needs a display. Week 1 also needs Tk. |
| OOP factorization | The test-writing assignment intentionally includes an unfinished `factorize`. Its failures belong to the exercise. |

For the original drawing exercise, run `uv run --locked --group graphics python course2-oop-patterns-python/week1/examples/draw.py`.
