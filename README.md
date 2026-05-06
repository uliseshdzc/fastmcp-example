# FastMCP simple example
This is a simple example project that runs a MCP server to be used by a compatible agent.

## How to run the solution
I used Python 3.13 and Visual Studio Code as the IDE. There is already a `launch.json` configuration if using [Visual Studio Code](https://code.visualstudio.com/) and it is just necessary to press `F5`. Otherwise, launch the command 
```bash
python .\src\mcp_server.py
```

It is necessary to install the required libraries. They are all set in the requirements.txt file. In order to do this, run:
```bash
pip install -r requirements.txt
```

> [!NOTE]  
> [Python](https://www.python.org/downloads/) must be installed in order to run the scripts.