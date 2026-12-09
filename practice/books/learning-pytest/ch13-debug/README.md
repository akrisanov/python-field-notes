# Combining pdb and tox

The local `tox.ini` is a historical configuration excerpt. This directory has no
Cards package or tests. The original book invocation was:

```shell
tox -e py310 -- --pdb --no-cov
```

To try the same argument forwarding with Python 3.14, set up the
[chapter 11 Cards environment](../../../../projects/cards-ch11/README.md), then run the
following from that project directory.

```shell
uv run --locked --extra test --no-editable tox -c tox_posargs.ini.ini -e py314 -- --pdb --no-cov
```
