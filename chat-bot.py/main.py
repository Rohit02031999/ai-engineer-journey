import os
from dotenv import load_dotenv
from google import genai
from google.genai._interactions_errors import *
import time
import traceback

load_dotenv()
SYSTEM_INSTRUCTION = "I am a software developer and I want to be an AI engineer."
MAX_RETRY_COUNT = 3

def main():
    try:
        genai_api_key = os.getenv("GEMINI_KEY")
        genai_model = os.getenv("GEMINI_MODEL_SECOND_LITE")
        if not genai_api_key:
            raise Exception ("GEMINI_KEY is not set. Please check again.")
        elif not genai_model:
            raise Exception ("GEMINI_MODEL is not set. Please check again.")
        else:
            genai_api_key = genai_api_key.strip().strip("'").strip('"')
            genai_model = genai_model.strip().strip("'").strip('"')
        
        call_chat_bot(genai_api_key, genai_model)
    except Exception as e:
        error_text = str(e)
        if "API_KEY_INVALID" in error_text:
            print("Error: GEMINI_KEY is invalid. Please check again.")
        elif "Please verify the model name against the supported list:" in error_text:
            print("Error: Model name is invalid. Please check again.")
        else:
            print(f"Error: {e}")
        # traceback.print_exc()


def call_chat_bot(genai_api_key, genai_model):
    client = genai.Client(api_key=genai_api_key)
    chat_history = []
    total_token_consumed = 0
    model_output_text = []
    retry_count = 0
    got_chunk = False
    stream_completed = False

    while True:
        print("----------------------------------------------------------------------------------")
        retry_count = 0

        user_input = input("Ask Gemini: ")

        if not user_input or not user_input.strip():
            continue
        elif user_input.strip().lower() == '/quit':
            print("Goodbye!!!")
            break
        elif user_input.strip().lower() == '/reset':
            chat_history = []
            print("Chat history has been cleaned.")
            continue
        else:
            chat_history.append({
                "type": "user_input",
                "content": [{
                    "type": "text",
                    "text": user_input
                }]
            })

        while (retry_count <= MAX_RETRY_COUNT):
            try:
                retry_count+=1
                got_chunk = False
                stream_completed = False
                interactions = client.interactions.create(
                                    model=genai_model,
                                    system_instruction=SYSTEM_INSTRUCTION,
                                    input=chat_history,
                                    generation_config={
                                        'temperature': 0.8,
                                        'thinking_level': 'medium',
                                        'max_output_tokens': 500
                                    },
                                    store=False,
                                    stream=True
                                )
                model_output_text = []
                for event in interactions:
                    got_chunk = True
                    if event.event_type == "step.delta" and event.delta.type == "text":
                        print(event.delta.text, end="", flush=True)
                        model_output_text.append(event.delta.text)
        
                    if event.event_type == "interaction.completed":
                        stream_completed = True
                        total_token_consumed+= int(event.interaction.usage.total_tokens)

                break
            except APIConnectionError:
                if retry_count <= MAX_RETRY_COUNT:
                    print("Connection failed. Retring {}/{}...".format(retry_count, MAX_RETRY_COUNT+1))
                    time.sleep(2)
                else: 
                    raise Exception("Something went wrong. Please check your connectivity.")
            except Exception as e:
                raise Exception(e)

        if not got_chunk:
            chat_history.pop()
            print("No reply from GEMINI. Please try again")

        if got_chunk and not stream_completed:
            chat_history.pop()
            print("\nConnection lost during the interaction. Please try again.")

        if model_output_text and stream_completed:
            print("\nTotal token usage: ",total_token_consumed)
            
            chat_history.append({
                "type": "model_output",
                "content": [{
                    "type": "text",
                    "text": "".join(model_output_text)
                }]
            })


if __name__ == "__main__":
    main()