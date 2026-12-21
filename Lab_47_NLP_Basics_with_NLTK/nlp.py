# Lab 47: Natural Language Processing Basics with NLTK

import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer

# Sample text
sample_text = (
    "Natural Language Processing (NLP) enables computers to understand "
    "and communicate in human language. It's an exciting field!"
)

# Task 2: Sentence tokenization
sentences = sent_tokenize(sample_text)
print("Sentences:", sentences)

# Task 2: Word tokenization
words = word_tokenize(sample_text)
print("Tokens:", words)

# Task 3: Stopword removal
stop_words = set(stopwords.words("english"))
filtered_words = [
    word for word in words
    if word.lower() not in stop_words
]
print("Filtered:", filtered_words)

# Task 3: Stemming
ps = PorterStemmer()
stemmed_words = [ps.stem(word) for word in filtered_words]
print("Stems:", stemmed_words)

# Optional extension: Lemmatization
lemmatizer = WordNetLemmatizer()
lemmas = [
    lemmatizer.lemmatize(word.lower())
    for word in filtered_words
]
print("Lemmas:", lemmas)
