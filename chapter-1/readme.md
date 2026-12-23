# Python Learning — Chapter 1, Day 1

This chapter covers the first Python basics:

- Printing text with `print()`
- Writing single-line and multi-line comments
- Importing and using a Python module
- Installing and using the `pyjokes` module

## 1. Hello World

```python
print("Hello, World!")
```

Output:

```text
Hello, World!
```

## 2. Comments in Python

Comments are notes for people reading the code. Python ignores them when the program runs.

### Single-line comment

Use `#` for a single-line comment:

```python
# This is a single-line comment
print("Hello, Python!")
```

### Multi-line comment

Triple quotes can be used for a multi-line comment or documentation string:

```python
"""
This is a multi-line comment.
It can contain several lines of notes.
"""

print("Learning Python")
```

## 3. Using the `pyjokes` Module

Install `pyjokes` from the terminal:

```powershell
pip install pyjokes
```

Create a file named `joke.py`:

```python
import pyjokes

joke = pyjokes.get_joke()
print(joke)
```

Run it with:

```powershell
python joke.py
```

## Complete Day 1 Example

```python
"""Chapter 1, Day 1: Python basics."""

import pyjokes

# Print a greeting
print("Hello, World!")

# Print a joke from the pyjokes module
print(pyjokes.get_joke())
```

## What I Learned

- `print()` displays output on the screen.
- `#` starts a single-line comment.
- Triple quotes can hold multi-line comments or documentation strings.
- `import` lets a program use code from a module.
- `pyjokes.get_joke()` returns a random programming joke.