# Lab 2: Setting Up Python for ML

## 1. Objectives

- Install Python 3.x on Ubuntu 24.04.
- Create and manage a Python virtual environment.
- Install NumPy, Pandas, and Scikit-learn.

## 2. Environment

- Operating System: Ubuntu 24.04
- Python Version: 3.12.3
- Pip Version: 24.0
- Virtual Environment: myenv

## 3. Lab Tasks Completed

### Task 1: Python Installation

Updated Ubuntu package lists and installed Python 3, python3-venv, and python3-pip.

Verified Python installation successfully.

### Task 2: Virtual Environment Setup

- Checked Python venv module availability.
- Created the project virtual environment named `myenv`.
- Activated the virtual environment.
- Verified the Python interpreter path.

### Task 3: Machine Learning Libraries

Installed the required packages with pinned versions:

| Package | Version |
|---|---|
| NumPy | 1.26.4 |
| Pandas | 2.2.2 |
| Scikit-learn | 1.5.2 |

## 4. Verification

Commands used:

```bash
python --version
which python
python -c 'import numpy,pandas,sklearn; print(numpy.__version__,pandas.__version__,sklearn.__version__)'
```

Verified output:

```text
Python 3.12.3
1.26.4 2.2.2 1.5.2
```

Virtual environment structure:

```text
bin
include
lib
lib64
pyvenv.cfg
```

## 5. Project Files

- `requirements.txt` — pinned package dependencies.
- `.gitignore` — excludes virtual environment and cache files.
- `evidence/setup_verification.txt` — Python, pip, and library verification.
- `evidence/venv_structure.txt` — virtual environment structure and venv help output.

## 6. Conclusion

Successfully installed Python 3.12.3, created and activated a virtual environment, and installed and verified the required NumPy, Pandas, and Scikit-learn versions.

All three lab tasks were completed and verified successfully.
