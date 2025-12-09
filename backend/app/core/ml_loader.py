import joblib, pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from .config import MODEL_PATH, UNIVERSITIES_PATH
from app.utils.text_preprocessing import preprocess_text_for_tfidf

class Assets:
    classifier=None
    universities_df=None
    tfidf=None
    uni_matrix=None

assets=Assets()

def load_assets():
    assets.classifier = joblib.load(MODEL_PATH)

    assets.universities_df = pd.read_csv(UNIVERSITIES_PATH)
    u = assets.universities_df
    u["combined_text"]=(
        u["Nom de l'Université/École"].fillna("")+" "+
        u["Nom du Programme/Diplôme"].fillna("")+" "+
        u["Compétences Acquises/Enseignées"].fillna("")+" "+
        u["Domaine(s) IT Couvert(s)"].fillna("")
    )
    u["processed_text"]=u["combined_text"].apply(preprocess_text_for_tfidf)

    assets.tfidf=TfidfVectorizer(max_features=5000,min_df=2,max_df=0.85,ngram_range=(1,2))
    assets.uni_matrix=assets.tfidf.fit_transform(u["processed_text"])
    print("✅ API assets loaded")
