import pandas as pd, re
from collections import Counter

def get_sector_keywords():
    return {
        "Informatique": ["informatique","it","tech","digital","software","développeur","developer","python","java","web","sql","data"],
        "Telecom": ["telecom","télécommunication","réseau","4g","5g","wifi"],
        "Finance": ["finance","banque","assurance","audit","comptable"],
        "Marketing": ["marketing","communication","seo","sem","brand"],
        "Conseil": ["consultant","conseil","strategy"],
        "Production": ["production","industrie","maintenance"],
        "Ressources Humaines": ["rh","ressources humaines","recrutement","hr"],
        "Vente": ["vente","sales","commercial"],
        "Support": ["support","helpdesk","assistance"],
        "Gestion": ["gestion","management","chef de projet","project manager"]
    }

def extract_sector_from_text(text, sector_keywords):
    if not text or pd.isna(text): return "Autre"
    text=text.lower()
    matched=[]
    for sector, kws in sector_keywords.items():
        for kw in kws:
            if kw in text:
                matched.append(sector); break
    if matched:
        return Counter(matched).most_common(1)[0][0]
    return "Autre"

def extract_sector(title, description, existing_sector):
    if pd.notna(existing_sector) and str(existing_sector).strip():
        return str(existing_sector).strip()
    text=f"{title} {description}"
    return extract_sector_from_text(text, get_sector_keywords())

def get_job_category_keywords():
    return {
        "Science & IA": ["data scientist","machine learning","ai","deep learning","big data","intelligence artificielle"],
        "Développement": ["développeur","developer","software engineer","full stack","backend","frontend","web developer"],
        "Gestion de Projet": ["chef de projet","project manager","scrum master","product owner"],
        "Infrastructure": ["devops","cloud","network","security","administrateur système"],
        "Analyse": ["analyst","analyste","business intelligence","data analyst"],
        "Consultation": ["consultant","conseil","advisory"],
        "Support": ["support","helpdesk"],
        "Management": ["manager","responsable","director","lead"]
    }

def extract_job_category_from_text(text, job_category_keywords):
    if not text or pd.isna(text): return "Autre"
    text=text.lower()
    matched=[]
    for cat, kws in job_category_keywords.items():
        for kw in kws:
            if kw in text:
                matched.append(cat); break
    if matched:
        return Counter(matched).most_common(1)[0][0]
    return "Autre"

def extract_job_category(title, description):
    text=f"{title} {description}"
    return extract_job_category_from_text(text, get_job_category_keywords())

STOP_WORDS = {"ET","OU","DE","LA","LE","DU","DES","UN","UNE","AVEC","POUR",
              "DANS","SUR","AND","OR","THE","A","AN","WITH","FOR","IN","ON","OF"}

def clean_competence(competence_text):
    if pd.isna(competence_text) or not str(competence_text).strip():
        return ""
    comps=re.split(r"[,\-\s]+", str(competence_text).upper())
    comps=[c.strip() for c in comps if c.strip() and c not in STOP_WORDS and len(c)>1 and not c.isdigit()]
    return ", ".join(comps)

def apply_all_extractions(df):
    dfp=df.copy()
    dfp["sector_extracted"]=dfp.apply(
        lambda r: extract_sector(r.get("title"), r.get("description"), r.get("sector")),
        axis=1
    )
    dfp["job_category"]=dfp.apply(
        lambda r: extract_job_category(r.get("title"), r.get("description")),
        axis=1
    )
    if "Competence" in dfp.columns:
        dfp["competence_cleaned"]=dfp["Competence"].apply(clean_competence)
    return dfp
