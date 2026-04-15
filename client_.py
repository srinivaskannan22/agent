from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from langchain_mcp_adapters.tools import load_mcp_tools
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq
import asyncio
import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv('GROQ_API_KEY')
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is not set. Please add it to your .env file.")

os.environ["GROQ_API_KEY"] = GROQ_API_KEY

model = ChatGroq(model="llama3-8b-8192", temperature=0)

server_params = StdioServerParameters(
    command="python",      
    args=["mcp_server.py"]
)

async def run_agent():
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            print("MCP Session Initialized.")

            tools = await load_mcp_tools(session)
            tool_names = [tool.name for tool in tools]
            print(f"Loaded Tools: {tool_names}")
            system_instruction = f"You can ONLY use these tools: {', '.join(tool_names)}. " \
                                 f"If you cannot complete part of the request with them, say so."

            agent = create_react_agent(model, tools=tools, prompt=system_instruction)
            print("ReAct Agent Created.")
            print("Invoking agent with query")
            response = await agent.ainvoke({
                "messages": [
                    ("user", "Add 7 and 9 using the available tool.")
                ]
            })

            print("Agent invocation complete.")
            return response["messages"][-1].content

if __name__ == "__main__":
    print("Starting MCP Client...")
    result = asyncio.run(run_agent())
    print("\nAgent Final Response:")
    print(result)
