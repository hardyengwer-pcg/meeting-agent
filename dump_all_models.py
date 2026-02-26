import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

with open("full_dump.json", "w", encoding="utf-8") as f:
    models = []
    for m in client.models.list():
        try:
            # Try model_dump() first (Pydantic style)
            if hasattr(m, 'model_dump'):
                models.append(m.model_dump())
            else:
                # Manual dump of safe types
                d = {}
                for attr in dir(m):
                    if not attr.startswith('_'):
                        try:
                            val = getattr(m, attr)
                            if isinstance(val, (list, dict, str, int, bool)):
                                d[attr] = val
                        except:
                            pass
                models.append(d)
        except Exception as e:
            print(f"Error dumping {m.name}: {e}")
    
    json.dump(models, f, indent=2)

print(f"Dumped {len(models)} models to full_dump.json")
