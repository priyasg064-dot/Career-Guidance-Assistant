from nltk.tokenize import wordpunct_tokenize

def clean(text):
    # lowercase -> tokenize -> remove punctuation -> plural to singular
    words = [w for w in wordpunct_tokenize(text.lower()) if w.isalnum()]
    return " ".join(w[:-1] if len(w) > 3 and w.endswith("s")
                    and not w.endswith("ss") else w for w in words)
