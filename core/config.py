import os 
from agno.models.google import Gemini
from dotenv import load_dotenv

load_dotenv()

IA_API_KEY= os.getenv("GEMINI_API")

gemini_model = Gemini(
    id="gemini-2.5-flash",
    api_key=IA_API_KEY,
)

