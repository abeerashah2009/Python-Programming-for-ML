import random
from nltk.corpus import wordnet

random.seed(42)
text = "Data augmentation is a technique to expand dataset diversity."

def synonym_replacement(text, n):
    words = text.split()
    new_words = words.copy()
    candidates = []

    for i, word in enumerate(words):
        clean = word.strip(".,").lower()
        synonyms = {
            lemma.name().replace("_", " ")
            for syn in wordnet.synsets(clean)
            for lemma in syn.lemmas()
        }
        synonyms.discard(clean)
        if synonyms:
            candidates.append((i, sorted(synonyms)))

    selected = random.sample(candidates, min(n, len(candidates)))
    for i, synonyms in selected:
        new_words[i] = random.choice(synonyms)

    return " ".join(new_words)

augmented = synonym_replacement(text, 2)
print("Original:", text)
print("Augmented:", augmented)
print("Text augmentation completed:", augmented != text)
