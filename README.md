<div align="center">

# 🐞 Bug Hunt

**A debugging game: read a short function, see how it fails, and find the wrong line.**

<a href="https://github.com/fifthdivisionghost/bug-hunt/actions/workflows/tests.yml"><img alt="Test status" src="https://github.com/fifthdivisionghost/bug-hunt/actions/workflows/tests.yml/badge.svg"></a>
<img alt="python: 3.8+" src="https://img.shields.io/badge/python-3.8%2B-ef4444?style=flat-square">
<img alt="dependencies: none" src="https://img.shields.io/badge/dependencies-none-ef4444?style=flat-square">

<img src="assets/demo.svg" alt="Bug Hunt running in a terminal">

</div>

## ✨ Features

- Five short functions, each with one mistake put there on purpose
- Shows a real failing result as the clue
- Two points on the first try, one on the second, then the fix explained

## 🚀 Quick start

```bash
git clone https://github.com/fifthdivisionghost/bug-hunt.git
cd bug-hunt
python3 main.py
```

Needs Python 3.8 or newer. There is nothing to install.

## 🧩 Python concepts used

`Debugging` · `FizzBuzz` · `Digit problems` · `range limits` · `Edge cases`

## 📁 Project layout

| File | What it holds |
| --- | --- |
| [`main.py`](main.py) | Prompts and printing |
| [`puzzles.py`](puzzles.py) | The puzzles, and code that tests them |
| [`test_puzzles.py`](test_puzzles.py) | Unit tests |

## 🧪 Tests

```bash
python3 -m unittest
```

The same tests run on GitHub for Python 3.8 and 3.13 after every push.
