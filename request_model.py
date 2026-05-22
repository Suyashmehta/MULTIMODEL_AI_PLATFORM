from pydantic import BaseModel

class TextAnalysisRequest(BaseModel):
    text:str
    model_type:str