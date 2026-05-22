from transformers import pipeline

class HuggingfaceService:
    def __init__(self):
        self.classifier = pipeline(
            "sentiment-analysis",
            model= "distilbert-base-uncased-finetuned-sst-2-english"
        )

    def analyze(self,text:str):
        result = self.classifier(text)
        return result[0]