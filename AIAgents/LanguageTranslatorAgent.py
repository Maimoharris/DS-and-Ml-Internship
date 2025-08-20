from langchain.chat_models import init_chat_model
from langchain.agents import initialize_agent,AgentType
from dotenv import load_dotenv
from langchain_community.tools import DuckDuckGoSearchRun

from langchain_google_community import GoogleSearchAPIWrapper
import os
load_dotenv()

gemini_api_key=os.getenv("GEMINI_API_KEY")
model=init_chat_model(model="gemini-2.5-flash",model_provider="google_genai",api_key=gemini_api_key)

tools=[DuckDuckGoSearchRun()]

agent=initialize_agent(
    tools=tools,
    llm=model,
    agent_type=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)

def translate_text(text, target_language):

    prompt = f"Translate the following text to {target_language}: {text}"
    response = agent.invoke(prompt)
    return response.get("output", "Translation failed")

translate_text("Hello Guys Welcome to this edition of Penetration Testing","spanish")