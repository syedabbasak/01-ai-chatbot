from dotenv import load_dotenv
import os

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME")
#print(f"GROQ_API_KEY: {GROQ_API_KEY}")
#print(f"MODEL_NAME: {MODEL_NAME}")
