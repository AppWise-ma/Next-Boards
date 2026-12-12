# Next Boards in Devin Desktop (formerly Windsurf)

## Add the server

Add this to `~/.config/devin/mcp_config.json` (on Windows `%APPDATA%\devin\mcp_config.json`), or to `.devin/mcp_config.json` in a project:

```json
{
  "mcpServers": {
    "nextboards": {
      "url": "https://www.example.com/index.php?option=com_nextboards&task=mcp.handle&format=json",
      "transport": "http",
      "headers": { "Authorization": "Bearer nbm_your_key" }
    }
  }
}
```

Save, then refresh the MCP servers in Cascade. The Next Boards tools appear there.

## Older Windsurf versions

Windsurf before the rename reads `~/.codeium/windsurf/mcp_config.json` (**Windsurf Settings → Cascade → MCP Servers → View raw config**), with `serverUrl` instead of `url`:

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

Source: [Devin Desktop MCP documentation](https://docs.devin.ai/desktop/cascade/mcp).
