import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

print("Searching for models with bidiGenerateContent support...")
with open("model_capabilities.txt", "w", encoding="utf-8") as f:
    for m in client.models.list():
        f.write(f"Model: {m.name}\n")
        
        # Check all possible locations for supported methods
        methods = []
        if hasattr(m, 'supported_generation_methods'):
            methods = m.supported_generation_methods
        elif hasattr(m, 'supported_methods'):
            methods = m.supported_methods
        
        f.write(f"  Methods: {methods}\n")
        
        if methods and 'bidiGenerateContent' in methods:
            print(f"FOUND: {m.name} supports bidiGenerateContent")
            f.write(f"  *** SUPPORTS LIVE API ***\n")
        
        f.write("-" * 20 + "\n")

print("Done. Results in model_capabilities.txt")
