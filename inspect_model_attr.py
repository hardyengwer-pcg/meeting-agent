import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

models = list(client.models.list())
if models:
    m = models[0]
    print(f"Attributes of {m.name}:")
    print(dir(m))
    # Also print some common ones if they exist
    for attr in ['supported_generation_methods', 'capabilities', 'methods']:
        if hasattr(m, attr):
            print(f"{attr}: {getattr(m, attr)}")
else:
    print("No models found.")
