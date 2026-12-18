# Lab 8: Python Data Structures - Dictionaries and Sets

## Objectives

- Learn to create and manage Python dictionaries.
- Access, update, and add dictionary key-value pairs.
- Create and manipulate sets.
- Perform set union and intersection operations.
- Understand unique elements and practical data structure usage.

## Environment

- Operating System: Ubuntu 24.04
- Python: 3.12.3
- Virtual Environment: `venv`

## Task 1: Creating Dictionaries

Created `student.py` with a student dictionary containing name, age, and major.

Created `dicts.py` with a book dictionary containing:
- Title: To Kill a Mockingbird
- Author: Harper Lee
- Publication year: 1960

**Result:** Both dictionaries were created and printed successfully.

## Task 2: Accessing and Updating Dictionary Values

Performed the following operations in `dicts.py`:

1. Accessed the author's name using the `author` key.
2. Updated the publication year from 1960 to 1961.
3. Added a new `genre` key with the value `Fiction`.
4. Displayed all dictionary keys.

**Result:** All dictionary operations and assertions passed.

## Task 3: Creating and Manipulating Sets

Created `sets.py` and performed these operations:

- Created a set containing apple, banana, and cherry.
- Added orange using `add()`.
- Removed banana using `remove()`.
- Used `discard()` to safely handle an already-removed element.
- Combined sets using `union()`.
- Found common elements using `intersection()`.
- Used `sorted()` for consistent output.

**Result:** Set operations and all assertions passed.

## Verification Results

| Check | Result |
|---|---|
| Student dictionary creation | PASS |
| Book dictionary creation | PASS |
| Dictionary value access | PASS |
| Dictionary value update | PASS |
| Adding a dictionary key | PASS |
| Set creation | PASS |
| Set add, remove and discard | PASS |
| Set union | PASS |
| Set intersection | PASS |
| Automated assertions | PASS |
| Python syntax compilation | PASS |

## Project Structure

```text
Lab_8_Python_Data_Structures_Dictionaries_and_Sets/
├── .gitignore
├── README.md
├── student.py
├── dicts.py
├── sets.py
├── evidence/
│   ├── student_output.txt
│   ├── book_dictionary.txt
│   ├── dictionary_operations.txt
│   ├── dictionary_final.txt
│   ├── sets_output.txt
│   ├── sets_final.txt
│   └── verification.txt
└── venv/  (excluded from Git)
```

## Conclusion

Successfully completed the lab tasks for Python dictionaries and sets. Practised storing and updating key-value pairs, managing unique elements, and performing union and intersection operations. All automated checks and Python syntax compilation passed.
