from pydantic import BaseModel

class AnalysisResponse(BaseModel):
    text:str
    label:str
    score:float
    model_used: str