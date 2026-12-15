import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_KEY"))
previous_interaction=''

while True:
    user_input = input("Ask gemini: ")
    if previous_interaction:
        interactions = client.interactions.create(
                        model = os.getenv("GEMINI_MODEL_SECOND_LITE"),
                        system_instruction='My name is XYZ. I love to watch anime.',
                        input = user_input,
                        generation_config={
                            'temperature': 1.5,
                            'max_output_tokens': 500,
                            'thinking_level': 'medium'
                        },
                        previous_interaction_id=previous_interaction
                    )
        print(interactions.output_text)
    else:
        interactions = client.interactions.create(
                        model = os.getenv("GEMINI_MODEL_SECOND_LITE"),
                        system_instruction='My name is XYZ. I love to watch anime.',
                        input = user_input,
                        generation_config={
                            'temperature': 1.5,
                            'max_output_tokens': 500,
                            'thinking_level': 'medium'
                        },
                    )
        print(interactions.output_text)
    previous_interaction = interactions.id