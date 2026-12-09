# Debugging and performance

- [Logging](logging.ipynb) configures levels, formatting, and file output.
- [Debugging](debugging.ipynb) stops in pdb while reading the serialization fixture.
- [Speeding up Python](13_speed_up_python_code_example.ipynb) times and profiles a matrix multiplication example. Select the root `profiling` group for `line_profiler`.
- [ASTs](ast.ipynb) and [bytecode](15_bytecode.ipynb) inspect how Python represents and executes source.

Run the notebooks from this directory. Recorded timings and disassembly reflect
the interpreter and machine that produced them. Use
`uv run --locked python -m doctest fast_python.py` to check the matrix examples
before comparing timings.
