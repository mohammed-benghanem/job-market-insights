import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from src.utils.text_preprocessing import preprocess_text_for_tfidf, clean_and_split_skills

def prepare_universities(universities_path):
    u=pd.read_csv(universities_path)
    u["combined_text"]=(
        u["Nom de l'Université/École"].fillna("")+" "+
        u["Nom du Programme/Diplôme"].fillna("")+" "+
        u["Compétences Acquises/Enseignées"].fillna("")+" "+
        u["Domaine(s) IT Couvert(s)"].fillna("")
    )
    u["processed_text"]=u["combined_text"].apply(preprocess_text_for_tfidf)
    tfidf=TfidfVectorizer(max_features=5000, min_df=2, max_df=0.85, ngram_range=(1,2))
    mat=tfidf.fit_transform(u["processed_text"])
    return u, tfidf, mat

def recommend(u, tfidf, mat, title, desc, req="", skills="", top_n=10):
    job_text=f"{title} {desc} {req} {skills}"
    vec=tfidf.transform([preprocess_text_for_tfidf(job_text)])
    sim=cosine_similarity(vec, mat).flatten()
    u=u.copy()
    u["similarity_score"]=sim
    return u.sort_values("similarity_score", ascending=False).head(top_n)
