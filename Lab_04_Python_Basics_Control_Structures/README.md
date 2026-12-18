# Lab 4: Python Basics - Control Structures

## Objectives
- Understand Python control structures.
- Apply `if`, `else`, and `elif` conditions.
- Implement `for` and `while` loops.
- Test control flow using sample data and user input.

## Environment
- OS: Ubuntu 24.04.5 LTS
- Python: 3.12.3
- Repository: Python-Programming-for-ML

## Task 1: If-Else Conditions

Created and executed `control.py` to test conditional statements.

### Step 1: If Statement
- Temperature: 30
- Output: `It's a warm day!`

### Step 2: If-Else
- Temperature: 20
- Output: `It's a cool day!`

### Step 3: Elif Conditions
- Temperature: 15
- Output: `It's a cool day!`
- Changed temperature to 22.
- Output: `It's a mild day!`

## Task 2: For and While Loops

### For Loop
Used `range(5)` to print iterations from 0 to 4.

### While Loop
Used a counter starting at 0 and continued while the counter was less than 5. The counter was incremented after each iteration.

## Task 3: Control Flow with Sample Data

Created `parity.py` to read a number from standard input or a command-line argument.

- Input: 7
- Output: `The number is odd.`
- Input: 10
- Output: `The number is even.`

## Case Study: Inventory Management

Created an inventory dictionary containing apples, bananas, and oranges.

The program checks whether each fruit quantity is below the restocking threshold of 10.

Results:
- Apples: Sufficiently stocked (15)
- Bananas: Restock required (5)
- Oranges: Sufficiently stocked (12)

## Verification

- Python version checked: 3.12.3
- `control.py` executed successfully.
- `parity.py` executed successfully.
- Python syntax compilation passed.
- Evidence outputs saved in the `evidence/` directory.

## Project Files

- `control.py`
- `parity.py`
- `evidence/if_output.txt`
- `evidence/else_output.txt`
- `evidence/elif_cool_output.txt`
- `evidence/elif_mild_output.txt`
- `evidence/for_loop_output.txt`
- `evidence/while_loop_output.txt`
- `evidence/parity_odd.txt`
- `evidence/parity_even.txt`
- `evidence/inventory_output.txt`
- `evidence/verification.txt`

## Conclusion

Successfully completed the Python control structures lab. Practiced conditional statements, loops, command-line input, parity checking, and inventory management using Python 3.12.3.
