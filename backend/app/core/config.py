from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[3]  # ✅ root du projet

DATA_DIR = BASE_DIR / "data" / "processed"

MODEL_PATH = DATA_DIR / "best_job_classifier.joblib"
UNIVERSITIES_PATH = DATA_DIR / "universities.csv"
