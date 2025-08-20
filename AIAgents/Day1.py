from langchain_openai import ChatOpenAI
from langchain.agents import initialize_agent, AgentType
from langchain.tools import Tool


llm=ChatOpenAI(model="gpt-4o", temperature=0.0)

def hello_tool(input_text):
    return "Hello, " + input_text + "!"

tools=Tool(name=["hello_tool"],
           func="hello_tool", 
           description="A tool that greets the user with a hello message.")


Agent=initialize_agent(tools,llm,AgentType=AgentType.ZERO_SHOT_REACT_DESCRIPTION,verbose=True)



if __name__ == "__main__":
    response = Agent.run("Say hello to Maimo")
    print("\nFinal Agent Output:", response)