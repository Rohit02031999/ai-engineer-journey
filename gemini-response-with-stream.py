import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_KEY"))

while True:
    user_input = input("Ask gemini: ")
    interactions = client.interactions.create(
                    model = os.getenv("GEMINI_MODEL_SECOND_LITE"),
                    system_instruction='My name is XYZ. I love to watch anime.',
                    input = user_input,
                    generation_config={
                        'temperature': 1.5,
                        'max_output_tokens': 500,
                        'thinking_level': 'medium'
                    },
                    stream=True
                )
    for event in interactions:
        if event.event_type == 'step.delta':
            if event.delta.type == 'text':
                print(event.delta.text)