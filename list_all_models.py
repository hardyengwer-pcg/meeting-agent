import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

with open("full_model_list.txt", "w", encoding="utf-8") as f:
    f.write("--- Full Model List ---\n")
    for m in client.models.list():
        f.write(f"Name: {m.name}\n")
        f.write(f"  Display Name: {m.display_name}\n")
        f.write(f"  Supported Methods: {m.supported_generation_methods}\n")
        f.write("-" * 20 + "\n")
    f.write("--- End ---\n")
