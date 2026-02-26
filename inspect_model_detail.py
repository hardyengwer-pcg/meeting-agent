from google import genai
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# Try with v1alpha
client = genai.Client(api_key=api_key, http_options={'api_version': 'v1alpha'})

model_name = "models/gemini-2.0-flash" 
# or gemini-2.0-flash-001

try:
    m = client.models.get(model=model_name)
    print(f"Model: {m.name}")
    for attr in dir(m):
        if not attr.startswith('_'):
            try:
                val = getattr(m, attr)
                print(f"  {attr}: {val}")
            except:
                pass
except Exception as e:
    print(f"Error getting model: {e}")
