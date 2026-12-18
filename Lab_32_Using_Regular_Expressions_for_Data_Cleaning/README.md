# Lab 32: Using Regular Expressions for Data Cleaning

## Objectives
- Understand basic regular expressions (regex).
- Write patterns to match and extract text.
- Use Python's built-in `re` module.
- Clean and normalize sample data using regex.

## Prerequisites
- Python 3.12+
- Basic Python strings, lists, and programming knowledge.
- No external packages required.

## Lab Tasks

### Task 1: Regex Pattern Matching
- Used `re.search()` to find a phone number.
- Pattern: `\d{3}-\d{3}-\d{4}`
- Successfully matched `123-456-7890`.

### Task 2: Email Extraction
- Used `re.findall()` to extract email addresses.
- Successfully extracted:
  - `info@example.com`
  - `support@example.org`

### Task 3a: Remove Punctuation
- Used `re.sub()` with the pattern `[^\w\s]`.
- Removed punctuation from the sample text.
- Verified the cleaned output using an assertion.

### Task 3b: Phone Number Normalization
- Used capturing groups and backreferences.
- Converted three phone number formats into:
  `123-456-7890`
- Verified all normalized numbers.

## Files
- `regex_clean.py` — Complete implementation of all lab tasks.
- `evidence/regex_output.txt` — Execution output.
- `evidence/environment.txt` — Python environment details.
- `requirements.txt` — No external dependencies.
- `.gitignore` — Excludes unnecessary generated files.

## Execution

```bash
python3 regex_clean.py
```

## Verification
- Python compilation successful.
- Phone number matching passed.
- Email extraction passed.
- Punctuation cleaning passed.
- Phone normalization passed.
- All assertions passed.

**Final Result: ALL REGEX LAB TASKS PASSED**
