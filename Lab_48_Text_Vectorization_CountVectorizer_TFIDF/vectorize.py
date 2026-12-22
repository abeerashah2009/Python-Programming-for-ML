import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.feature_extraction.text import TfidfTransformer, TfidfVectorizer

documents = [
    'Text analysis is an interesting field.',
    'Machine Learning is part of data science.',
    'Text analysis involves understanding data.',
]

# Task 1: CountVectorizer
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(documents)
terms = vectorizer.get_feature_names_out()

pd.set_option('display.width', 200)
pd.set_option('display.max_columns', None)

print("Vocabulary size:", len(terms))
print("Vocabulary:", list(terms))

count_df = pd.DataFrame(X.toarray(), columns=terms)
print("\nVectorized Data (Counts):")
print(count_df)

# Task 2: TF-IDF
tfidf_transformer = TfidfTransformer()
tfidf_matrix = tfidf_transformer.fit_transform(X)

tfidf_df = pd.DataFrame(
    tfidf_matrix.toarray(), columns=terms
).round(3)

print("\nTF-IDF Matrix:")
print(tfidf_df)

text_index = list(terms).index("text")
text_weight = tfidf_matrix.toarray()[0, text_index]

print("\nTF-IDF weight for 'text' in document 0:", round(text_weight, 3))

# Task 3: Compare both TF-IDF methods
tv = TfidfVectorizer()
tv_matrix = tv.fit_transform(documents)

same_result = np.allclose(
    tv_matrix.toarray(), tfidf_matrix.toarray()
)

print("\nSame TF-IDF from TfidfVectorizer:", same_result)

assert len(terms) == 14
assert same_result
assert round(text_weight, 3) == 0.349

print("All Lab 48 checks passed.")
