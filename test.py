import os
from pathlib import Path
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parent / ".env"

print("Current folder:", Path.cwd())
print("ENV file path:", env_path)
print("ENV file exists:", env_path.is_file())

load_dotenv(env_path, override=True)

key = os.getenv("GEMINI_API_KEY")

if key:
    print("API key loaded successfully")
    print("Key length:", len(key))
else:
    print("ERROR: API key is not loading")