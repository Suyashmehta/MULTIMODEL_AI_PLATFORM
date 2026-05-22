from services.huggingfaceServices import HuggingfaceService
from services.openAI import OpenaiService

class Routers:
    def __init__(self):
        self.huggingfaceServices = HuggingfaceService()
        self.openaiservices = OpenaiService()

    def analyze_text(self, text:str,model_type:str):
        if model_type == "huggingface":
            result = self.huggingfaceServices.analyze(text)
            return {
                "label": result["label"],
                "score": result["score"],
                "model_used": "huggingface"
            }
        
        elif model_type == "openai" :
            result = self.openaiservices.analyze(text)
            return{
                "label": result["label"],
                "score": result["score"],
                "model_used": "openai"
            }
        
        else:
            raise ValueError("Invalid Model Type!!")