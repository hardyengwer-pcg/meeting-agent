from google import genai
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

try:
    client = genai.Client(api_key=api_key, http_options={'api_version': 'v1alpha'})
    print(f"Client attributes: {dir(client)}")
    if hasattr(client, 'models'):
        print(f"client.models attributes: {dir(client.models)}")
    else:
        print("client has no 'models' attribute")
except Exception as e:
    print(f"Error during inspection: {e}")
