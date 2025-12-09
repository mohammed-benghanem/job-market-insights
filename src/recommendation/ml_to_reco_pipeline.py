from src.modeling.predict_job_category import load_model, predict_category
from src.recommendation.university_recommender import prepare_universities
from src.utils.text_preprocessing import clean_and_split_skills
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd

category_to_domain = {
    "Développement": ["Web","Software","Full Stack","Programmation","Génie logiciel"],
    "Science & IA": ["Data Science","IA","Machine Learning","Big Data","AI"],
    "Infrastructure": ["Cloud","DevOps","Cybersecurity","Réseau","Systèmes"],
    "Gestion de Projet": ["Management","Project Management","Systèmes d'information"],
    "Support": ["Support","Helpdesk","Maintenance"],
    "Management": ["Management","IT Management","Leadership"]
}
category_weights = {
    "Développement": (0.4,0.6),
    "Science & IA": (0.3,0.7),
    "Infrastructure": (0.4,0.6),
    "Gestion de Projet": (0.7,0.3),
    "Support": (0.6,0.4),
    "Management": (0.7,0.3)
}

def init_pipeline(model_path, universities_path):
    clf = load_model(model_path)
    u, tfidf, mat = prepare_universities(universities_path)
    return clf, u, tfidf, mat

def recommend_ml_to_reco(clf, u, tfidf, mat, title, desc, req="", skills="", top_n=10):
    pred_cat = predict_category(clf, title, desc)

    # filter by cat domains
    fu = u.copy()
    allowed = category_to_domain.get(pred_cat, [])
    if allowed and "Domaine(s) IT Couvert(s)" in fu.columns:
        mask = fu["Domaine(s) IT Couvert(s)"].fillna("").apply(
            lambda d: any(a.lower() in d.lower() for a in allowed)
        )
        if mask.any():
            fu = fu[mask].copy()

    fmat = tfidf.transform(fu["processed_text"])

    # cosine similarity
    job_text = f"{title} {desc} {req} {skills}"
    vec = tfidf.transform([job_text])
    sim = cosine_similarity(vec, fmat).flatten()
    fu["similarity_score"] = sim

    # skill coverage
    job_sk = clean_and_split_skills(skills)
    covs=[]; miss=[]
    for _, row in fu.iterrows():
        uni_sk = clean_and_split_skills(row.get("Compétences Acquises/Enseignées",""))
        if len(job_sk)==0:
            cov=0.0; missing=set()
        else:
            cov=len(job_sk & uni_sk)/len(job_sk)
            missing=job_sk-uni_sk
        covs.append(cov)
        miss.append(", ".join(sorted(missing)) if missing else "Aucune")
    fu["skill_coverage_ratio"]=covs
    fu["missing_skills"]=miss

    w_text, w_sk = category_weights.get(pred_cat, (0.5,0.5))
    fu["final_score"]=w_text*fu["similarity_score"]+w_sk*fu["skill_coverage_ratio"]

    cols=[
        "Nom de l'Université/École","Nom du Programme/Diplôme",
        "Domaine(s) IT Couvert(s)","Compétences Acquises/Enseignées",
        "similarity_score","skill_coverage_ratio","final_score","missing_skills"
    ]
    cols=[c for c in cols if c in fu.columns]

    return pred_cat, fu.sort_values("final_score", ascending=False).head(top_n)[cols]
