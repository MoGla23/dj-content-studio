import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent / ".env")

if __name__ == "__main__":
    print("OpenAI key found:", bool(os.getenv("OPENAI_API_KEY")))
    print("Cohere key found:", bool(os.getenv("COHERE_API_KEY")))