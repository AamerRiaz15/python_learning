# Python List Comprehensions Practice

A simple Python exercise demonstrating common list comprehension patterns.

## Concepts Practised

- Filtering lists
- Conditional expressions
- Transforming data
- Combining filtering and transformation

## Code Overview

The program works with a list of student scores:

```python
scores = [45, 78, 92, 34, 67, 88, 53, 99, 41]
```

### 1. Filter Passing Scores

Creates a new list containing only scores that are 50 or higher.

```python
fifty_or_higher = [num for num in scores if num >= 50]
```

### 2. Pass/Fail Labels

Creates a list that labels each score as either "pass" or "fail".

```python
pass_and_fail_list = [
    'pass' if num >= 50 else 'fail'
    for num in scores
]
```

### 3. Square Passing Scores

Creates a list containing the squared values of passing scores.

```python
squares_list = [num * num for num in scores if num >= 50]
```

## Example Output

```text
[45, 78, 92, 34, 67, 88, 53, 99, 41]
['pass', 'pass', 'pass', 'pass', 'pass', 'pass']
['fail', 'pass', 'pass', 'fail', 'pass', 'pass', 'pass', 'pass', 'fail']
[6084, 8464, 4489, 7744, 2809, 9801]
```

## Learning Goal

Learn how to use list comprehensions to:
- filter data
- transform data
- apply conditional logic
- write concise Python code
