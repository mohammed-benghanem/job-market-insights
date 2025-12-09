from sklearn.metrics.pairwise import cosine_similarity
from app.core.ml_loader import assets
from app.utils.text_preprocessing import preprocess_text_for_tfidf, clean_and_split_skills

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

def recommend_universities(pred_category, title, description, requirements="", skills_raw="", top_n=10):
    u=assets.universities_df.copy()

    allowed=category_to_domain.get(pred_category,[])
    if allowed and "Domaine(s) IT Couvert(s)" in u.columns:
        mask=u["Domaine(s) IT Couvert(s)"].fillna("").apply(
            lambda d:any(a.lower() in d.lower() for a in allowed)
        )
        if mask.any(): u=u[mask].copy()

    job_text=f"{title} {description} {requirements} {skills_raw}"
    job_vec=assets.tfidf.transform([preprocess_text_for_tfidf(job_text)])
    uni_mat=assets.tfidf.transform(u["processed_text"])
    sim=cosine_similarity(job_vec, uni_mat).flatten()
    u["similarity_score"]=sim

    job_sk=clean_and_split_skills(skills_raw)
    covs=[]; miss=[]
    for _,row in u.iterrows():
        uni_sk=clean_and_split_skills(row.get("Compétences Acquises/Enseignées",""))
        if len(job_sk)==0:
            cov=0.0; missing=set()
        else:
            cov=len(job_sk & uni_sk)/len(job_sk)
            missing=job_sk-uni_sk
        covs.append(cov)
        miss.append(", ".join(sorted(missing)) if missing else "Aucune")
    u["skill_coverage_ratio"]=covs
    u["missing_skills"]=miss

    w_text,w_sk=category_weights.get(pred_category,(0.5,0.5))
    u["final_score"]=w_text*u["similarity_score"]+w_sk*u["skill_coverage_ratio"]

    cols=["Nom de l'Université/École","Nom du Programme/Diplôme","Domaine(s) IT Couvert(s)",
          "Compétences Acquises/Enseignées","similarity_score","skill_coverage_ratio","final_score","missing_skills"]
    cols=[c for c in cols if c in u.columns]
    return u.sort_values("final_score", ascending=False).head(top_n)[cols]
