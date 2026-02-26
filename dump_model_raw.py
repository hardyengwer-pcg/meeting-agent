import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

print("Dumping first model to find attribute names...")
models = list(client.models.list())
if models:
    m = models[0]
    # The models in google-genai are typically Pydantic models with a .model_dump() or can be converted to dict
    try:
        if hasattr(m, 'model_dump'):
            print(json.dumps(m.model_dump(), indent=2))
        else:
            # Fallback to checking attributes manually
            print(f"Attributes: {dir(m)}")
            # Try to find something that looks like capabilities
            for attr in dir(m):
                if not attr.startswith('_'):
                    try:
                        val = getattr(m, attr)
                        if isinstance(val, (list, dict, str, int, bool)):
                            print(f"{attr}: {val}")
                    except:
                        pass
    except Exception as e:
        print(f"Error dumping: {e}")
else:
    print("No models found.")
