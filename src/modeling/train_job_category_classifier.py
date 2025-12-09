import pandas as pd, numpy as np, re, joblib, nltk
from datetime import datetime
import matplotlib.pyplot as plt, seaborn as sns
from nltk.corpus import stopwords
from nltk.stem.snowball import SnowballStemmer
from nltk.tokenize import word_tokenize

from sklearn.model_selection import train_test_split, StratifiedKFold, GridSearchCV
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.naive_bayes import MultinomialNB

from src.utils.io_helpers import DATA_PROCESSED

try:
    nltk.download("stopwords", quiet=True)
    nltk.download("punkt", quiet=True)
    nltk.download("punkt_tab", quiet=True)
except:
    pass

stemmer = SnowballStemmer("french")
stop_words = set(stopwords.words("french"))

def clean_text(text):
    if not isinstance(text, str): return ""
    text=text.lower()
    text=re.sub(r"[^a-zA-ZÀ-ÿ\s]", " ", text)
    tokens=word_tokenize(text, language="french", preserve_line=True)
    tokens=[stemmer.stem(w) for w in tokens if w not in stop_words and len(w)>1]
    return " ".join(tokens)

def train():
    df=pd.read_csv(DATA_PROCESSED/"cleaned_merged_jobs.csv")
    for c in ["title","description"]:
        df[c]=df[c].fillna("")

    df["combined_text"]=(df["title"].apply(clean_text)+" "+df["description"].apply(clean_text))
    df.dropna(subset=["job_category"], inplace=True)
    df_model=df[df["job_category"]!="Autres"].copy()

    X=df_model["combined_text"]; y=df_model["job_category"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,y,test_size=0.25,random_state=42,stratify=y
    )

    cv=StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

    grids={
        "LogisticRegression":(
            Pipeline([("tfidf",TfidfVectorizer()),("clf",LogisticRegression(
                random_state=42, solver="liblinear", class_weight="balanced"
            ))]),
            {
                "tfidf__max_features":[3000,5000,8000],
                "tfidf__ngram_range":[(1,1),(1,2)],
                "tfidf__min_df":[2,5],
                "clf__C":[0.5,1,2]
            }
        ),
        "LinearSVC":(
            Pipeline([("tfidf",TfidfVectorizer()),("clf",LinearSVC(
                random_state=42, class_weight="balanced"
            ))]),
            {
                "tfidf__max_features":[3000,5000,8000],
                "tfidf__ngram_range":[(1,1),(1,2)],
                "tfidf__min_df":[2,5],
                "clf__C":[0.5,1,2]
            }
        ),
        "MultinomialNB":(
            Pipeline([("tfidf",TfidfVectorizer()),("clf",MultinomialNB())]),
            {
                "tfidf__max_features":[3000,5000,8000],
                "tfidf__ngram_range":[(1,1),(1,2)],
                "tfidf__min_df":[2,5],
                "clf__alpha":[0.1,0.5,1.0]
            }
        )
    }

    best_models={}
    for name,(pipe,params) in grids.items():
        print("\n====================",name,"====================")
        grid=GridSearchCV(pipe, params, cv=cv, scoring="f1_macro", n_jobs=-1, verbose=1)
        grid.fit(X_train,y_train)
        best_models[name]={
            "estimator":grid.best_estimator_,
            "cv_f1":grid.best_score_
        }
        print("best:",grid.best_params_, "cv_f1:",grid.best_score_)

    best_name=max(best_models, key=lambda k:best_models[k]["cv_f1"])
    best_model=best_models[best_name]["estimator"]
    print("\n🏆 BEST =",best_name)

    best_model.fit(X_train,y_train)
    y_pred=best_model.predict(X_test)

    print("Accuracy:",accuracy_score(y_test,y_pred))
    print(classification_report(y_test,y_pred))

    cm=confusion_matrix(y_test,y_pred, labels=best_model.classes_)
    plt.figure(figsize=(9,6))
    sns.heatmap(cm, cmap="Blues", xticklabels=best_model.classes_, yticklabels=best_model.classes_)
    plt.title(f"Confusion Matrix - {best_name}")
    plt.tight_layout(); plt.show()

    ts=datetime.now().strftime("%Y%m%d_%H%M")
    out=DATA_PROCESSED/f"best_job_classifier_{best_name}_{ts}.joblib"
    joblib.dump(best_model, out)
    print("✅ saved", out)
    return out

if __name__=="__main__":
    train()
