# Run MCP locally
# uv run mcp dev g1mcp.py

Run in the Dev server locally

![alt text](image.png)

STDIO: Standard Input Output

command : uv

arguments: it should show which files is running and it contains tools
"run --with mcp mcp run g1mcp.py"


How to connect the MCP using Endpoint

1. write JSON file

{
    "mcpServers":{
        "guru-mcp":{
                "command":"uv",
                "args": [
                    "run",
                    "--directory",
                    "/Users/I321724/GURU_API_LEARNING",
                    "g1mcp.py"
       ]
    }
    }
}

# Using python 
# npx @modelcontextprotocol/inspector python mcp_server.py

# re : regular expression module

