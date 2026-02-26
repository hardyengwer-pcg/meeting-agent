from google import genai
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

print("Listing models...")
for m in client.models.list():
    print(f"Name: {m.name}")
    # Print all attributes that are not private
    attrs = [a for a in dir(m) if not a.startswith('_')]
    print(f"  Attributes: {attrs}")
    if hasattr(m, 'supported_generation_methods'):
        print(f"  Supported: {m.supported_generation_methods}")
    print("-" * 20)
