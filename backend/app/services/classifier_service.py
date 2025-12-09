from app.core.ml_loader import assets
from app.utils.text_preprocessing import clean_text_for_ml

def predict_category(title, description):
    text=clean_text_for_ml(title+" "+description)
    return assets.classifier.predict([text])[0]
