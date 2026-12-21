# Lab 47: Natural Language Processing Basics with NLTK

## Objectives
- Understand basic Natural Language Processing concepts.
- Perform sentence and word tokenization.
- Remove English stopwords.
- Apply Porter stemming.
- Perform optional WordNet lemmatization.

## Environment
- OS: Ubuntu 24.04
- Python: 3.12.3
- NLTK: 3.9.1

## NLTK Data
Successfully downloaded:
- punkt_tab
- stopwords
- wordnet

## Implementation

The Python script `nlp.py` processes a sample English text using NLTK.

### Processing Steps
1. Sentence tokenization using `sent_tokenize`.
2. Word tokenization using `word_tokenize`.
3. Stopword removal using the English stopwords corpus.
4. Stemming using PorterStemmer.
5. Lemmatization using WordNetLemmatizer.

## Results

| Operation | Result |
|---|---|
| Sentence tokenization | 2 sentences |
| Word tokenization | Successful |
| Stopword removal | Successful |
| Porter stemming | Successful |
| WordNet lemmatization | Successful |

### Example Results
- `Natural` → `natur` (stemming)
- `Language` → `languag` (stemming)
- `computers` → `computer` (lemmatization)

## Analysis
The NLTK pipeline successfully separated text into sentences and words. Common English stopwords were removed, and stemming and lemmatization transformed words into simplified forms.

## Conclusion
The lab successfully demonstrated fundamental NLP preprocessing techniques using NLTK. These operations provide a foundation for more advanced text-processing and machine-learning applications.

## Evidence
- `evidence/environment-setup.txt`
- `evidence/task-results.txt`
- `nlp.py`
- `run.log`
