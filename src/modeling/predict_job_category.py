import joblib
from src.utils.text_preprocessing import clean_text_for_ml

def load_model(path):
    return joblib.load(path)

def predict_category(model, title, description):
    text=clean_text_for_ml(title+" "+description)
    return model.predict([text])[0]
