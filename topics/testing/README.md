# Testing

Start with the [testing notebook](10_testing.ipynb) for doctest, unittest, and
pytest, then use the [pytest notes](10_pytest.md) and [mocking notebook](mock.ipynb).
The RLE, suffix-removal, and [Hypothesis sorting](test_sorted.py) examples include
deliberate failures. The Widget unittest is a passing example.

Run the Widget test from this directory.

```sh
uv run --locked python widget_test.py
```

Continue with [Learning pytest](../../practice/books/learning-pytest/README.md)
for fixtures, parametrization, marking, tox, and plugins. The mock notebook
uses Requests from the root `examples` group.
