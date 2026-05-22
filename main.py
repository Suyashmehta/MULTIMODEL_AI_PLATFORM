from fastapi import FastAPI,HTTPException
from model.request_model import TextAnalysisRequest
from services.router_service import Routers
app = FastAPI()
router_service = Routers()

@app.get("/")
def home():
    return {
        "message" : "Running Successfully!"
    }

@app.post("/analyze")
def analyze_text(request:TextAnalysisRequest):
    try:
        result = router_service.analyze_text(
        request.text,
        request.model_type
        )

        return {
        "text": request.text,
        "label": result["label"],
        "score": result["score"],
            "model_used": result["model_used"]
        }
    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

