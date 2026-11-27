# Nested JSON - Printing Student Scores

## Overview

This beginner Python exercise demonstrates how to:

- Load JSON data using Python's `json` module
- Convert JSON into a Python dictionary with `json.loads()`
- Access nested data using dictionary keys
- Loop through a list inside a dictionary
- Retrieve values from nested dictionaries

## Concepts Practiced

- JSON parsing
- Dictionaries
- Lists
- `for` loops
- Accessing nested data structures

## Example Data

```python
{
    "students": [
        {"name": "Ali", "age": 20, "grade": 85},
        {"name": "Sara", "age": 22, "grade": 92},
        {"name": "John", "age": 19, "grade": 78}
    ]
}
```

## What the Program Does

The program:

1. Loads the JSON data.
2. Converts it into a Python dictionary.
3. Accesses the `"students"` list.
4. Loops through each student.
5. Prints information about each student.

### Example Output

```text
Ali is 20 and scored 85.
Sara is 22 and scored 92.
John is 19 and scored 78.
```

## Key Learning Point

The top-level object is a dictionary containing a key called `"students"`.

```python
dict1["students"]
```

This gives access to the list of student records.

The loop:

```python
for student in dict1["students"]:
```

iterates through each student dictionary one at a time, allowing access to values such as:

```python
student["name"]
student["age"]
student["grade"]
```

## Difficulty

**Beginner**
