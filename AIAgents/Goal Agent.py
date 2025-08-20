from langchain_google_genai import GoogleGenerativeAI
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
chatmodel = GoogleGenerativeAI(model="gemini-1.5-flash", temperature=0.1, api_key=api_key)

result=chatmodel.predict("Define Physics")

print(result)