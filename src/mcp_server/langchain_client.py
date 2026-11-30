import asyncio
from uuid import uuid4

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.mcp import MCPAdapter
from langchain.messages import HumanMessage
from langgraph.checkpoint.memory import InMemorySaver
from langchain_groq import ChatGroq

load_dotenv()

mcp_adapter = MCPAdapter("http://127.0.0.1:8000/mcp")

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)

async def main():
    async with mcp_adapter:
        tools = await mcp_adapter.list_tools()

        agent = create_agent(
            model=llm,
            tools=tools,
            system_prompt="you are a helpful task management assistant",
            checkpoint = InMemorySaver()
        )