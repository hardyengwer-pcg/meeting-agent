from google import genai
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

def inspect_recursive(obj, name, log_file, depth=0):
    if depth > 3:
        return
    indent = "  " * depth
    try:
        obj_type = str(type(obj))
        attrs = [a for a in dir(obj) if not a.startswith('__')]
        log_file.write(f"{indent}{name} (Type: {obj_type})\n")
        log_file.write(f"{indent}Attributes: {', '.join(attrs)}\n\n")
        
        for attr in attrs:
            # specifically look for interesting sub-objects
            if attr in ['models', 'aio', 'live', 'chats', 'files', 'operations']:
                try:
                    sub_obj = getattr(obj, attr)
                    inspect_recursive(sub_obj, f"{name}.{attr}", log_file, depth + 1)
                except Exception as e:
                    log_file.write(f"{indent}  Error getting {attr}: {e}\n")
    except Exception as e:
        log_file.write(f"{indent}Error inspecting {name}: {e}\n")

client = genai.Client(api_key=api_key, http_options={'api_version': 'v1alpha'})
with open("sdk_inspection.txt", "w") as f:
    f.write("--- Detailed SDK Inspection ---\n")
    inspect_recursive(client, "client", f)
    f.write("--- End ---\n")
