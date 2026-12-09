# Next Boards in Google Antigravity

Google Antigravity connects to remote MCP servers with headers directly.

## Add the server

In the agent panel open **MCP Servers → Manage MCP Servers → View raw config**. This opens `~/.gemini/config/mcp_config.json` (a project can have its own in `.agents/mcp_config.json`). Add:

```json
{
  "mcpServers": {
    "nextboards": {
      "serverUrl": "https://www.example.com/index.php?option=com_nextboards&task=mcp.handle&format=json",
      "headers": { "Authorization": "Bearer nbm_your_key" }
    }
  }
}
```

Save, then click **Refresh** under the installed MCP servers. `nextboards` is listed with its tools.

## Try it

In the agent chat: "Show the open cards of the Sprint board in the In Progress list", or "Write this week's status report for the Website board".
