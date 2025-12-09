import re, pandas as pd, nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

try:
    nltk.download("stopwords", quiet=True)
    nltk.download("punkt", quiet=True)
    nltk.download("punkt_tab", quiet=True)
except:
    pass

stop_words_fr = set(stopwords.words("french"))
stop_words_en = set(stopwords.words("english"))
all_stop_words = stop_words_fr.union(stop_words_en)

def clean_text_for_ml(text: str) -> str:
    if not isinstance(text, str): return ""
    text = text.lower()
    text = re.sub(r"[^a-zA-ZÀ-ÿ\s]", " ", text)
    tokens = word_tokenize(text, language="french", preserve_line=True)
    tokens = [w for w in tokens if w not in stop_words_fr and len(w) > 1]
    return " ".join(tokens)

def preprocess_text_for_tfidf(text: str) -> str:
    if pd.isna(text) or not isinstance(text, str): return ""
    text = text.lower()
    text = re.sub(r"[^a-zA-ZÀ-ÿ\s]", " ", text)
    tokens = word_tokenize(text, language="french", preserve_line=True)
    tokens = [w for w in tokens if w not in all_stop_words and len(w) > 1]
    return " ".join(tokens)

def clean_and_split_skills(skills_string: str):
    if pd.isna(skills_string) or not isinstance(skills_string, str):
        return set()
    cleaned = re.sub(r"[,\-/\(\)]", " ", skills_string.lower())
    tokens = re.findall(r"[a-zA-ZÀ-ÿ]+", cleaned)
    tokens = [w for w in tokens if w not in all_stop_words and len(w) > 1]
    return set(tokens)
