# Python `map()` Exercise

This exercise demonstrates how to use Python's `map()` function to apply a transformation to every item in a list.

## Objective

Convert a list of temperatures from Celsius to Fahrenheit using:

- A regular function
- A lambda function

## Formula

```text
F = C × 9/5 + 32
```

## Code

```python
celsius = [0, 10, 20, 30, 40]

def to_fahrenheit(num):
    return num * 9/5 + 32

converted_temps = list(map(to_fahrenheit, celsius))

converted_temps_lambda = list(
    map(lambda x: x * 9/5 + 32, celsius)
)

print(converted_temps)
print(converted_temps_lambda)
```

## Output

```python
[32.0, 50.0, 68.0, 86.0, 104.0]
[32.0, 50.0, 68.0, 86.0, 104.0]
```

## What I Learned

- How to define and use functions.
- How to use `map()` to apply a function to every item in a list.
- How `map()` returns a map object that is often converted to a list using `list()`.
- How lambda functions can be used as a shorter alternative to named functions.

## Key Syntax

```python
map(function, iterable)
```

Example:

```python
numbers = [1, 2, 3]

doubled = list(map(lambda x: x * 2, numbers))
```

Output:

```python
[2, 4, 6]
```
