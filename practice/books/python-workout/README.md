# Python Workout

Refresing my rustly Python skills through small exercises.

## Running the exercises

Use the repository's Python 3.14 uv project. The scripts use the standard library,
and the root `dev` group supplies pytest, Ruff, and ty when needed.

Run these examples from this directory. The chapter 3 file-reading exercise uses
`fiction.txt` in its working directory.

```sh
uv run --locked python ch02/02_sum.py
(cd ch03 && uv run --locked python 03_nonsensical_sentence.py)
```

---

(C) 2025 Andrey Krisanov
