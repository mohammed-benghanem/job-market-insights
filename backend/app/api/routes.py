from fastapi import APIRouter
from app.api.schemas import JobInput, PredictionOutput, RecommendationOutput
from app.services.classifier_service import predict_category
from app.services.recommender_service import recommend_universities

router=APIRouter()

@router.post("/predict", response_model=PredictionOutput)
def predict(job:JobInput):
    cat=predict_category(job.title, job.description)
    return {"predicted_category":cat}

@router.post("/recommend", response_model=RecommendationOutput)
def recommend(job:JobInput):
    cat=predict_category(job.title, job.description)
    recos=recommend_universities(cat, job.title, job.description, job.requirements, job.skills, job.top_n)
    return {"predicted_category":cat, "recommendations":recos.to_dict("records")}
