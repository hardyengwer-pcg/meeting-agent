from google import genai
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

print("Models supporting bidiGenerateContent:")
count = 0
for m in client.models.list():
    if hasattr(m, 'supported_generation_methods') and m.supported_generation_methods:
        if 'bidiGenerateContent' in m.supported_generation_methods:
            print(f" - {m.name}")
            count += 1

if count == 0:
    print("None found!")
