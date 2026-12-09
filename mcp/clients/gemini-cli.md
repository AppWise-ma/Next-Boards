# Next Boards in Gemini CLI

Gemini CLI connects to remote MCP servers with headers directly.

## Add the server

Add this to `~/.gemini/settings.json` (or `.gemini/settings.json` in a project):

```json
{
  "mcpServers": {
    "nextboards": {
      "httpUrl": "https://www.example.com/index.php?option=com_nextboards&task=mcp.handle&format=json",
      "headers": { "Authorization": "Bearer nbm_your_key" }
    }
  }
}
```

Use `httpUrl`, not `url`: that is the Streamable HTTP transport the server speaks. Keep the `Bearer ` before the key.

Start `gemini` and type `/mcp`: `nextboards` is listed with its tools.

## Try it

"Which cards on the Website board are overdue?", or "Turn these meeting notes into cards on the Sprint board".
