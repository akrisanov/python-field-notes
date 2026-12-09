# Modules and packages

The [import notebook](09_modules_packages_import.ipynb) uses the sibling
`useful.py` and [packagesample](packagesample/) to demonstrate imports,
package layout, and module execution. The [`__main__` note](is_main.ipynb)
covers the distinction between importing and running a module.

Run both commands from this directory.

```sh
uv run --locked python useful_exec.py
uv run --locked python -m packagesample
```

The import-hook section includes historical demonstrations that install packages
or load Python code over the network. Read those cells before running them.
