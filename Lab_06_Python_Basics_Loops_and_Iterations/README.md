# Lab 6: Python Basics - Loops and Iterations

## Objectives

- Understand Python loops and iterations.
- Practice `for` and `while` loops.
- Iterate through lists and print values.
- Track iterations using `enumerate()`.
- Control loop execution using conditions and counters.

## Environment

- Operating System: Ubuntu 24.04
- Python Version: 3.12.3
- Virtual Environment: `venv`
- Main Script: `loops.py`

## Task 1: For Loop

Created a list containing numbers from 1 to 5 and used a `for` loop to print every element.

**Output:**
```text
1
2
3
4
5
```

Verification: 5 lines printed successfully.

## Task 2: While Loop

Initialized `count = 0` and used a `while` loop with the condition `count < 5`. The counter was incremented by 1 during every iteration.

**Output:**
```text
Count is: 0
Count is: 1
Count is: 2
Count is: 3
Count is: 4
```

Verification: 5 iterations completed successfully.

## Task 3: Print Iteration Outputs

Used `enumerate()` to display iteration numbers alongside list values.

Also implemented an enhanced `while` loop displaying:
- Start of each iteration.
- Current counter value.
- End of each iteration.

The enhanced loops produced the expected iteration tracking output.

## Verification Results

| Check | Result |
|---|---|
| For loop | PASS |
| While loop | PASS |
| Enumerate loop | PASS |
| Iteration start/end messages | PASS |
| Total output lines | 35 |
| Automated assertions | PASS |
| Python syntax compilation | PASS |

## Project Structure

```text
Lab_6_Python_Basics_Loops_and_Iterations/
├── loops.py
├── README.md
├── .gitignore
└── evidence/
    ├── loops_output.txt
    └── verification.txt
```

## Conclusion

Successfully completed all three tasks using Python `for` loops, `while` loops, and `enumerate()`. Verified the expected 35 output lines and passed automated checks.
