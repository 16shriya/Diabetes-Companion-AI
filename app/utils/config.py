from dotenv import load_dotenv
import os

load_dotenv()

AIPIPE_API_KEY = os.getenv("AIPIPE_API_KEY")

OPENROUTER_URL = os.getenv("OPENROUTER_BASE_URL")

SECRET_KEY = os.getenv("SECRET_KEY")
