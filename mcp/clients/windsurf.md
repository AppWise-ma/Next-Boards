# Next Boards in Windsurf

## Add the server

Open **Windsurf Settings → Cascade → MCP Servers → View raw config** (`~/.codeium/windsurf/mcp_config.json`) and add:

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

Save, then press **Refresh** in the MCP panel. The Next Boards tools appear in Cascade.
