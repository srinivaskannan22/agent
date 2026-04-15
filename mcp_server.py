from mcp.server.fastmcp import FastMCP

mcp=FastMCP(name="demo",
            host='0.0.0.0',
            port=8050)

@mcp.tool()
def adding(a:int,b:int):
    return a+b

if __name__=="__main__":
    transport='stdio'
    if transport=='stdio':
        mcp.run(transport='stdio')


