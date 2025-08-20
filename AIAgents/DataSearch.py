from langchain.agents import initialize_agent,AgentType
from langchain_openai import ChatOpenAI
from langchain_community.tools import DuckDuckGoSearchRun
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
import os

#Tools
search_tool=DuckDuckGoSearchRun()

#model
load_dotenv()
# openai_api_key=os.getenv("OPENAI_API_KEY")
gemini_api_key=os.getenv("GEMINI_API_KEY")
# llm=ChatOpenAI(model="gpt-3.5-turbo",temperature=0,api_key=openai_api_key)
model=init_chat_model(model="gemini-2.5-flash", model_provider="google_genai",api_key=gemini_api_key)

#Create Agent
agent =initialize_agent(
    tools=[search_tool],
    llm=model,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)

Response=agent.invoke("What is the capital of france?")
print(Response)
