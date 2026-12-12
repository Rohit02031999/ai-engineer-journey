import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_KEY"))

user_input = input("Ask gemini: ")
interactions = client.interactions.create(
                    model = os.getenv("GEMINI_MODEL"),
                    input = user_input
                )
print(interactions.output_text)