# Lab 9: File I/O in Python for Data

## Objectives

- Understand file input and output operations in Python.
- Read data from text files.
- Write and append data to files.
- Handle file-related exceptions using try/except.

## Environment

- Operating System: Ubuntu 24.04
- Python: 3.12.3
- Virtual Environment: `.venv`
- Dependencies: Python standard library only

## Task 1: Read Data from a Text File

Created `sample.txt` containing three lines of sample Python-related text.

Implemented file reading in `fileio.py` using:
- `open()` in read mode (`r`).
- The `with` statement for safe file handling.
- `read()` to read the entire file.
- A `for` loop to read the file line by line.
- A counter to track the number of lines.

**Result:** All three lines were read successfully.

## Task 2: Write Data to a File

Created `output.txt` using write mode (`w`) and wrote two lines.

Used append mode (`a`) to add a third line without replacing the existing content.

**Result:** The output file contains exactly three lines.

## Task 3: Handle File Exceptions

Implemented exception handling for:
- `FileNotFoundError` when a file does not exist.
- `PermissionError` when access is denied.
- `OSError` for other operating system file errors.

Created a temporary `locked.txt` file and changed its permissions to `000` to verify permission handling as a normal user. The expected permission-denied message was confirmed. The temporary file was then cleaned up.

## Verification Results

| Check | Result |
|---|---|
| Read entire text file | PASS |
| Read file line by line | PASS |
| Count file lines | PASS |
| Write file | PASS |
| Append file data | PASS |
| FileNotFoundError handling | PASS |
| PermissionError handling | PASS |
| OSError handler implemented | PASS |
| Automated assertions | PASS |
| Python syntax compilation | PASS |

## Project Structure

```text
Lab_9_File_IO_in_Python_for_Data/
├── .gitignore
├── README.md
├── fileio.py
├── sample.txt
├── output.txt
└── evidence/
    ├── fileio_output.txt
    └── verification.txt
```

## Conclusion

Successfully completed the Python File I/O lab. Practised reading, writing, and appending text files, counting lines, and handling common file-related exceptions. All automated assertions and syntax checks passed.
