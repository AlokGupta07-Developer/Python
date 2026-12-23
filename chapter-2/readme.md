# Python Variables and Data Types — Chapter 2, Day 2

## 1. Variables

A variable stores a value in a program.

```python
name = "Alex"
age = 20
height = 5.8

print(name)
print(age)
print(height)
```

Python automatically detects the type of value assigned to a variable.

## 2. Common Data Types

### String (`str`)

Text is stored inside single or double quotes.

```python
name = "Alex"
message = 'Welcome to Python'
```

### Integer (`int`)

Whole numbers are integers.

```python
age = 20
score = 100
```

### Float (`float`)

Numbers with decimal points are floats.

```python
price = 99.99
temperature = 36.5
```

### Boolean (`bool`)

Boolean values are either `True` or `False`.

```python
is_logged_in = True
has_ticket = False
```

### List (`list`)

A list stores multiple values in an ordered, changeable collection.

```python
fruits = ["apple", "banana", "mango"]
```

### Tuple (`tuple`)

A tuple stores multiple values in an ordered, unchangeable collection.

```python
coordinates = (10, 20)
```

### Set (`set`)

A set stores unique values.

```python
numbers = {1, 2, 3, 3}
print(numbers)  # {1, 2, 3}
```

### Dictionary (`dict`)

A dictionary stores data as key-value pairs.

```python
student = {
    "name": "Alex",
    "age": 20,
}
```

### None (`NoneType`)

`None` represents the absence of a value.

```python
result = None
```

## 3. Checking a Data Type

Use the `type()` function:

```python
name = "Alex"
age = 20

print(type(name))  # <class 'str'>
print(type(age))   # <class 'int'>
```

## 4. Rules for Naming Variables

- A variable name can contain letters, numbers, and underscores.
- A variable name cannot start with a number.
- A variable name cannot contain spaces.
- A variable name cannot use special characters such as `@`, `-`, or `#`.
- Python variable names are case-sensitive.
- Do not use Python keywords such as `if`, `for`, `class`, or `True` as variable names.
- Use clear and meaningful names.
- Use `snake_case` for names with multiple words.

Valid examples:

```python
name = "Alex"
user_age = 20
student1 = "Sam"
```

Invalid examples:

```python
# 1name = "Alex"       # Cannot start with a number
# user-name = "Alex"   # Hyphen is not allowed
# user name = "Alex"   # Spaces are not allowed
# class = "Python"     # class is a Python keyword
```

## 5. Changing a Variable Value

```python
age = 20
age = 21

print(age)  # 21
```

## 6. Converting Data Types

Use functions such as `int()`, `float()`, and `str()` to convert values.

```python
number_text = "25"
number = int(number_text)

price = 10
price_text = str(price)

print(number + 5)  # 30
print(price_text)  # 10
```

## Summary

- Variables store values.
- Python has types such as `str`, `int`, `float`, `bool`, `list`, `tuple`, `set`, `dict`, and `NoneType`.
- Use `type()` to check a value's data type.
- Use meaningful `snake_case` variable names.
- Variable names are case-sensitive.
