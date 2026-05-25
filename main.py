import os

from langchain import agents

from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage
from langchain.tools import tool
from langchain.agents import create_agent
from langchain_tavily import TavilySearch

load_dotenv()


llm = ChatOllama(model="llama3.2", temperature=0.7)
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools)

def main():
    print("Initializing Ollama...")
    result = agent.invoke({"messages": [HumanMessage(content="What is the weather like in Tokyo?")]})
    print(f"Response: {result}")

   

if __name__ == "__main__":
    main()
