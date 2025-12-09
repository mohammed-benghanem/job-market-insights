from pydantic import BaseModel

class JobInput(BaseModel):
    title:str
    description:str
    requirements:str=""
    skills:str=""
    top_n:int=10

class PredictionOutput(BaseModel):
    predicted_category:str

class RecommendationOutput(BaseModel):
    predicted_category:str
    recommendations:list
