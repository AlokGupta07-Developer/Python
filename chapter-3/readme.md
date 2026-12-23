# Python Operators — Chapter 3, Day 3

Python operators are symbols and keywords used to perform operations on values.

## 1. Arithmetic Operators

```python
a = 10
b = 3

print(a + b)   # Addition: 13
print(a - b)   # Subtraction: 7
print(a * b)   # Multiplication: 30
print(a / b)   # Division: 3.333...
print(a // b)  # Floor division: 3
print(a % b)   # Remainder: 1
print(a ** b)  # Power: 1000
```

Operators: `+`, `-`, `*`, `/`, `//`, `%`, `**`

## 2. Comparison Operators

Comparison operators return `True` or `False`.

```python
a = 10
b = 5

print(a == b)  # Equal to
print(a != b)  # Not equal to
print(a > b)   # Greater than
print(a < b)   # Less than
print(a >= b)  # Greater than or equal to
print(a <= b)  # Less than or equal to
```

Operators: `==`, `!=`, `>`, `<`, `>=`, `<=`

## 3. Logical Operators

```python
age = 20
has_id = True

print(age >= 18 and has_id)  # True
print(age < 18 or has_id)    # True
print(not has_id)            # False
```

Operators:

- `and` — both conditions must be true
- `or` — at least one condition must be true
- `not` — reverses the result

## 4. Assignment Operators

```python
x = 10

x += 5   # x = x + 5
x -= 3   # x = x - 3
x *= 2   # x = x * 2
x /= 4   # x = x / 4
x //= 2  # x = x // 2
x %= 2   # x = x % 2
x **= 2  # x = x ** 2

print(x)
```

Operators: `=`, `+=`, `-=`, `*=`, `/=`, `//=`, `%=`, `**=`

## 5. Membership Operators

Membership operators check whether a value exists in a sequence.

```python
fruits = ["apple", "banana", "mango"]

print("apple" in fruits)       # True
print("orange" not in fruits)  # True
```

Operators: `in`, `not in`

## 6. Identity Operators

Identity operators check whether two variables refer to the same object.

```python
a = [1, 2, 3]
b = a
c = [1, 2, 3]

print(a is b)      # True
print(a is c)      # False
print(a is not c)  # True
```

Operators: `is`, `is not`

## Practice Example

```python
number = 10

if number > 0 and number % 2 == 0:
    print("The number is positive and even")
else:
    print("The number does not match both conditions")
```

## Summary

- Arithmetic operators perform calculations.
- Comparison operators compare values.
- Logical operators combine conditions.
- Assignment operators assign or update values.
- Membership operators check values in sequences.
- Identity operators compare object identity.
