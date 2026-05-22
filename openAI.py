import os

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


class OpenaiService:

    def __init__(self):

        self.client = OpenAI(
            api_key=os.getenv("Open_AI_API_Key")
        )

    def analyze(self, text: str):

        response = self.client.chat.completions.create(

            model="gpt-4.1-mini",

            messages=[
                {
                    "role": "system",
                    "content": "You are a sentiment analysis AI. Respond only with POSITIVE or NEGATIVE."
                },

                {
                    "role": "user",
                    "content": text
                }
            ]
        )

        label = response.choices[0].message.content.strip()

        return {
            "label": label,
            "score": 1.0
        }
