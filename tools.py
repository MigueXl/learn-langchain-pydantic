from typing import Optional
from dotenv import load_dotenv

from pydantic import BaseModel, Field
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough

from langchain.agents import create_agent


load_dotenv()

def check_weather(location: str) -> str:
    '''Return the weather forecast for the specified location.'''
    return f"It's always sunny in {location}"

def pizza_price(location: str) -> str:
    '''Return the weather forecast for the specified location.'''
    print()
    if "San Francisco" in location:
        price = 20
    else:
        price = 5
        
    return f"In {location} a pizza costs {price}$"


graph = create_agent(
    model="gpt-5-nano-2025-08-07",
    tools=[check_weather, pizza_price],
    system_prompt="You are a helpful assistant",
)
inputs = {"messages": [
    {"role": "user", "content": "what is the weather in sf"},
    {"role": "user", "content": "how much does a pizza cost in this place?"}
]}
for chunk in graph.stream(inputs, stream_mode="updates"):
    print(chunk)
