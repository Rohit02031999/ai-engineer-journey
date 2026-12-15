import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_KEY"))

history = []

while True:
    user_input = input("Ask gemini: ")
    history_input_content_map = {}
    history_input_content_map = {
        "type" : "text",
        "text": user_input
    }
    history_input_content_list = []
    history_input_content_list.append(history_input_content_map)

    history_input_map = {}
    history_input_map = {
        "type" : "user_input",
        "content" : history_input_content_list
    }
    history.append(history_input_map)

    interactions = client.interactions.create(
                    model = os.getenv("GEMINI_MODEL_SECOND_LITE"),
                    input = history
                )
    print(interactions.output_text)

    for step in interactions.steps:
        history.append(step.model_dump())