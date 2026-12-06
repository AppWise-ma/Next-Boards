# Next Boards in VS Code

VS Code (with GitHub Copilot in agent mode) connects to remote MCP servers.

## Add the server

Create `.vscode/mcp.json` in your workspace (or run **MCP: Add Server** from the Command Palette and choose *HTTP*):

```json
{
  "inputs": [
    {
      "type": "promptString",
      "id": "nextboards-mcp-key",
      "description": "Next Boards MCP key",
      "password": true
    }
  ],
  "servers": {
    "nextboards": {
      "type": "http",
      "url": "https://www.example.com/index.php?option=com_nextboards&task=mcp.handle&format=json",
      "headers": { "Authorization": "Bearer ${input:nextboards-mcp-key}" }
    }
  }
}
```

VS Code asks for the key the first time and stores it securely, so the file can be committed without it.

Start the server from the **Start** link above its entry, then open Copilot Chat in **Agent** mode and pick the Next Boards tools under the tools icon.
