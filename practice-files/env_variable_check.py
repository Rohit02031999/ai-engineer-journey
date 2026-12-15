import os
from dotenv import load_dotenv

load_dotenv()

test_api_key = os.getenv("TEST_API_KEY")
print(test_api_key)