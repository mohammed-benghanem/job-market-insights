from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

DATA_RAW = BASE_DIR / "data" / "raw"
DATA_INTERIM = BASE_DIR / "data" / "interim"
DATA_PROCESSED = BASE_DIR / "data" / "processed"
OUTPUT_FIG = BASE_DIR / "outputs" / "figures"

for p in [DATA_RAW, DATA_INTERIM, DATA_PROCESSED, OUTPUT_FIG]:
    p.mkdir(parents=True, exist_ok=True)

def save_csv(df, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False, encoding="utf-8")
    print(f"✅ saved: {path}")

def load_csv(path):
    return __import__("pandas").read_csv(path)
