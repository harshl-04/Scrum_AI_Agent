from langchain_groq import ChatGroq

from config import GROQ_API_KEY, MODEL_ID

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is required. Set it in your environment or .env file.")

llm = ChatGroq(
    model=MODEL_ID,
    api_key=GROQ_API_KEY,
    temperature=0,
)