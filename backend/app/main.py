from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import router
from app.core.ml_loader import load_assets

app = FastAPI(title="Job Market Insights API")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def startup():
    load_assets()


@app.get("/")
def root():
    return {"status": "ok"}

app.include_router(router)
