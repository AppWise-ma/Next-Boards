# Next Boards in Cursor

Cursor connects to remote MCP servers with headers directly.

## Add the server

Open **Cursor Settings → MCP → Add new global MCP server** (this edits `~/.cursor/mcp.json`), or create `.cursor/mcp.json` in a project, and add:

```json
{
  "mcpServers": {
    "nextboards": {
      "url": "https://www.example.com/index.php?option=com_nextboards&task=mcp.handle&format=json",
      "headers": { "Authorization": "Bearer nbm_your_key" }
    }
  }
}
```

The server shows a green dot in the MCP settings when it is connected, with the list of tools.

In a project file shared with others, use `"Authorization": "Bearer ${env:NEXTBOARDS_MCP_KEY}"` and let each person set `NEXTBOARDS_MCP_KEY`.

## Try it

In the Agent chat: "Show the open cards of the Sprint board in the In Progress list", or "Create a card on the Bugs board for the error in this stack trace".
