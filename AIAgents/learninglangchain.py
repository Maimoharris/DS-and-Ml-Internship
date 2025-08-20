from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
import os

api_key=os.getenv("GEMINI_API_KEY")


model=init_chat_model(model="gemini-2.5-flash", model_provider="google_genai",api_key=api_key)

response=model.invoke("What is a pen")
print(response.content)