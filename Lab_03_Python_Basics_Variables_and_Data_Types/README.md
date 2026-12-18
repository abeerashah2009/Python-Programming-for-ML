# Lab 3: Python Basics - Variables and Data Types

## 1. Objectives

- Understand Python data types: `int`, `float`, `str`, and `bool`.
- Declare variables and print their values.
- Explore implicit and explicit type conversion.

## 2. Environment

- Operating System: Ubuntu 24.04.5 LTS
- Python Version: 3.12.3
- Virtual Environment: `venv`
- Repository: Python-Programming-for-ML

## 3. Lab Tasks Completed

### Task 1: Declare Variables with Different Types

Created `vars.py` with four variables:

```python
age = 25
pi = 3.14159
name = "Alice"
is_student = True
```

Verified their types using `type()`.

Output:

```text
<class 'int'>
<class 'float'>
<class 'str'>
<class 'bool'>
```

### Task 2: Print Variable Values

Used the `print()` function to display all variable values.

Output:

```text
Name: Alice
Age: 25
PI value: 3.14159
Is student: True
```

### Task 3: Type Conversion

#### 3.1 Implicit Type Conversion

Added an integer and a float.

```python
result = age + 5.5
```

Output:

```text
Result: 30.5
<class 'float'>
```

#### 3.2 Explicit Type Conversion

Practiced converting a float to an integer and an integer to a string.

```text
Whole number: 3 <class 'int'>
Age as a string: 25 <class 'str'>
```

Also tested invalid conversion using `int("abc")` and handled the `ValueError` exception.

```text
Conversion error: invalid literal for int() with base 10: 'abc'
```

### Direct Conversion Test

Executed:

```bash
python -c "print(type(float('2.5')))"
```

Output:

```text
<class 'float'>
```

## 4. Project Files

- `vars.py` - Python variables, data types, printing, and conversion examples.
- `requirements.txt` - Documents that no external packages are required.
- `.gitignore` - Excludes virtual environment and Python cache files.
- `evidence/vars_output.txt` - Complete script execution output.
- `evidence/conversion_test.txt` - Direct conversion test output.
- `evidence/environment.txt` - Python environment details.

## 5. Verification

- All four data types verified successfully.
- Variable values printed correctly.
- Implicit conversion verified.
- Explicit conversions verified.
- Invalid conversion handled successfully.
- Python syntax check passed.

## 6. Conclusion

Successfully completed all Lab 3 tasks. Practiced Python variables, fundamental data types, printing values, implicit type conversion, explicit type conversion, and exception handling.
