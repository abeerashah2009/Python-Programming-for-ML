# Lab 7: Python Data Structures - Lists and Tuples

## Objectives

- Create and manipulate Python lists.
- Add and remove list elements.
- Access list elements using slicing.
- Create tuples and access tuple elements.
- Understand mutability and immutability.

## Environment

- Operating System: Ubuntu 24.04.5 LTS
- Python Version: 3.12.3
- Virtual Environment: `venv`
- Main Script: `lists.py`

## Task 1: Create and Manipulate Lists

Created a list containing apple, banana, and cherry.

Performed the following operations:
- `append()` to add orange.
- `insert()` to add grape at index 1.
- `remove()` to remove banana.
- `pop()` to remove an element by index.
- Slicing to extract selected elements.

**Output:**

```text
created: ['apple', 'banana', 'cherry']
after add: ['apple', 'grape', 'banana', 'cherry', 'orange']
removed banana, popped: cherry ['apple', 'grape', 'orange']
slice: ['grape', 'orange']
```

## Task 2: Create Tuples and Access Elements

Created a tuple containing carrot, broccoli, and spinach.

Accessed the first element using index 0.

**Output:**

```text
tuple: ('carrot', 'broccoli', 'spinach')
first: carrot
```

## Task 3: Mutability vs. Immutability

**List Mutability**

Changed the first list element from apple to kiwi.

```text
modified list: ['kiwi', 'grape', 'orange']
```

**Tuple Immutability**

Attempted to modify the first tuple element. Python correctly raised a `TypeError`, which was handled using `try` and `except`.

```text
TypeError: 'tuple' object does not support item assignment
tuple unchanged: ('carrot', 'broccoli', 'spinach')
```

## Verification Results

| Test | Result |
|---|---|
| List creation | PASS |
| Append and insert | PASS |
| Remove and pop | PASS |
| List slicing | PASS |
| Tuple creation | PASS |
| Tuple indexing | PASS |
| List modification | PASS |
| Tuple immutability | PASS |
| Automated assertions | PASS |
| Python syntax compilation | PASS |

## Project Structure

```text
Lab_7_Python_Data_Structures_Lists_and_Tuples/
├── lists.py
├── README.md
├── .gitignore
└── evidence/
    ├── lists_output.txt
    └── verification.txt
```

## Conclusion

Successfully completed all three lab tasks. Practised list creation, modification, insertion, deletion, slicing, tuple indexing, and the difference between mutable lists and immutable tuples.
