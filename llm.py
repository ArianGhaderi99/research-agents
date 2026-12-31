from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

MODEL_NAME = "gemini-3.5-flash-lite"


def get_llm(temperature: float = 0.3):
    return ChatGoogleGenerativeAI(model=MODEL_NAME, temperature=temperature)