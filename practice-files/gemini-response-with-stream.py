import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_KEY"))

history = []
temp_history = []

try:
    while True:
        temp_history = []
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
                        input = history,
                        generation_config={
                            'temperature': 1.5,
                            'max_output_tokens': 500,
                            'thinking_level': 'medium'
                        },
                        stream=True
                    )
        for event in interactions:
            if event.event_type == "step.delta" and event.delta.type == "text":
                print(event.delta.text)
                temp_history.append(event.delta.text)
            if event.event_type == "interaction.completed":
                print("Total token usage: ",event.interaction.usage.total_tokens)
        if temp_history:
            history.append({
                "type": "model_output",
                "content" : [{
                    "type": "text",
                    "text": "".join(temp_history)
                }]
            })

except Exception as e:
    print("something error occurred.")
    history.pop()

