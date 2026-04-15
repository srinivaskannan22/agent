import asyncio
from mcp import ClientSession,StdioServerParameters
from mcp.client.stdio import stdio_client
import nest_asyncio

nest_asyncio.apply()

async def main():
    server_params=StdioServerParameters(
        command='python',
        args=['mcp_server.py']
    )
    async with stdio_client(server_params)as (read_stream,write_stream):
        async with ClientSession(read_stream,write_stream) as session:
            await session.initialize()
            tool_result=await session.list_tools()
            print('available tools:')
            for tool in tool_result.tools:
                print(f'{tool.name}:{tool.description}')
            result=await session.call_tool('add',arguments={'a':2,"b":4})
            print(f'2+3={result.content[0].text}')


if __name__=="__main__":
    asyncio.run(main())
