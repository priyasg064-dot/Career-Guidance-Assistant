import json
import math
from collections import Counter
from preprocess import clean

with open("intents.json") as f:
    intents = json.load(f)

with open("careers.json") as f:
    career_words = {w for name in json.load(f)
                    for w in name.lower().replace("/", " ").split()}

def to_words(text):
    # Career names don't show the intent, so ignore them
    return Counter(w for w in clean(text).split() if w not in career_words)

examples = [(intent, to_words(t))
            for intent, texts in intents.items() for t in texts]

# Rare words get more weight than common words (IDF)
doc_count = Counter(word for _, words in examples for word in words)
idf = {w: math.log(len(examples) / n) + 1 for w, n in doc_count.items()}

def similarity(a, b):
    # Cosine similarity: 0 = nothing in common, 1 = same words
    dot = sum(a[w] * b[w] * idf.get(w, 0) ** 2 for w in a)
    size_a = math.sqrt(sum((n * idf.get(w, 0)) ** 2 for w, n in a.items()))
    size_b = math.sqrt(sum((n * idf.get(w, 0)) ** 2 for w, n in b.items()))
    return dot / (size_a * size_b) if size_a and size_b else 0

def predict(question):
    words = to_words(question)
    score, intent = max((similarity(words, ex), name) for name, ex in examples)
    return intent if score > 0.3 else "fallback"

if __name__ == "__main__":
    while True:
        question = input("You (type q to stop): ")
        if question == "q":
            break
        print("Intent:", predict(question))