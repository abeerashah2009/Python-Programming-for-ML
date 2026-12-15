# Lab 5: Python Basics - Functions

## Objectives
- Understand Python functions.
- Define functions with parameters.
- Return values using the `return` statement.
- Call functions with different arguments.

## Environment
- Operating System: Ubuntu 24.04.5 LTS
- Python: 3.12.3
- Repository: Python-Programming-for-ML

## Task 1: Define a Function with Parameters

Created `functions.py` with a function named `greet` that accepts a `name` parameter.

```python
def greet(name):
    print(f"Hello, {name}!")
```

Verified the function definition and saved the source code in the evidence directory.

## Task 2: Return a Value from a Function

Created a `square` function that accepts a number and returns its square.

```python
def square(number):
    return number * number
```

The function definition executed successfully.

## Task 3: Call Functions with Different Arguments

### Greeting Function
Called `greet()` with two different arguments.

Output:
```text
Hello, Alice!
Hello, Bob!
```

### Square Function
Called `square()` with 5 and 10.

Output:
```text
25 100
```

### Assertion Verification
Executed:
```bash
python3 -c 'import functions; assert functions.square(5)==25; print("ok")'
```

Result:
```text
ok
```

## Verification
- Python version: 3.12.3
- Function definitions: PASS
- Greeting calls: PASS
- Square calculations: PASS
- Assertion test: PASS
- Python syntax compilation: PASS

## Project Files
- `functions.py`
- `evidence/task1_function_definition.txt`
- `evidence/task2_return_value.txt`
- `evidence/task3_greet_output.txt`
- `evidence/task3_square_output.txt`
- `evidence/assertion_output.txt`
- `evidence/verification.txt`

## Conclusion
Successfully completed the Python functions lab. Practiced defining reusable functions, passing parameters, returning calculated values, and calling functions with different arguments.
