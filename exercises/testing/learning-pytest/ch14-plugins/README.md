# Plugins

## Running Tests in Parallel

From this chapter directory, select the root `pytest-book` group to load
pytest-repeat and pytest-xdist.

```shell
uv run --locked --group pytest-book pytest --count=10 -n=auto test_parallel.py
```

## Randomizing Test Order
