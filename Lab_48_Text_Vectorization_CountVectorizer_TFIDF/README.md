# Lab 48: Text Vectorization with CountVectorizer and TF-IDF

## Objectives

- Understand text vectorization in Natural Language Processing.
- Convert text documents into numerical word-count vectors.
- Apply TF-IDF transformation to measure word importance.
- Compare CountVectorizer and TF-IDF outputs.
- Verify that TfidfVectorizer produces the same result as CountVectorizer followed by TfidfTransformer.

## Environment

- OS: Ubuntu 24.04
- Python: 3.12.3
- scikit-learn: 1.5.2
- pandas: 2.2.3
- NumPy: 2.5.5

## Implementation

The `vectorize.py` script uses three sample text documents.

### Task 1: CountVectorizer

- Imported NumPy, pandas, and CountVectorizer.
- Created a vocabulary from the sample documents.
- Converted documents into a word-count matrix.
- Displayed the vocabulary and count matrix using pandas DataFrame.

**Result:** Vocabulary size was 14.

### Task 2: TF-IDF Transformation

- Applied TfidfTransformer to the count matrix.
- Generated and displayed the TF-IDF matrix.
- Checked the TF-IDF weight of the word `text` in the first document.

**Verified TF-IDF weight:** 0.349

### Task 3: Compare Vectorization Methods

- Applied TfidfVectorizer directly to the sample documents.
- Compared its output with CountVectorizer followed by TfidfTransformer.
- Used NumPy `allclose()` to verify numerical equality.

**Result:** Both methods produced identical TF-IDF values.

## Results Summary

| Check | Result |
|---|---|
| Vocabulary size | 14 |
| CountVectorizer | Passed |
| TF-IDF transformation | Passed |
| Manual TF-IDF verification | 0.349 |
| TfidfVectorizer comparison | True |
| Assertions | All passed |

## Analysis

CountVectorizer represents each document through the frequency of vocabulary words. TF-IDF assigns weights based on term frequency and inverse document frequency, reducing the relative importance of words appearing in multiple documents.

The experiment confirmed that TfidfVectorizer produces the same numerical output as the two-step CountVectorizer and TfidfTransformer approach.

## Conclusion

The lab successfully demonstrated text vectorization using CountVectorizer and TF-IDF. Both techniques convert textual documents into numerical representations suitable for machine learning. TF-IDF provides weighted features that reflect the relative importance of words across the document collection.

## Evidence

- `evidence/environment-setup.txt`
- `evidence/task-results.txt`
- `vectorize.py`
- `run.log`
