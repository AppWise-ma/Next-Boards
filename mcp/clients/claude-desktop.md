# Next Boards in Claude Desktop

Claude Desktop reaches a remote server with a bearer key through the small `mcp-remote` bridge, which needs [Node.js](https://nodejs.org) 18 or later.

## Add the server

1. In Claude Desktop, open **Settings → Developer → Edit Config**. This opens `claude_desktop_config.json`.
2. Add the `nextboards` entry with your own address and MCP key:

```json
{
  "mcpServers": {
    "nextboards": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-remote",
        "https://www.example.com/index.php?option=com_nextboards&task=mcp.handle&format=json",
        "--header",
        "Authorization:${AUTH_HEADER}"
      ],
      "env": { "AUTH_HEADER": "Bearer nbm_your_key" }
    }
  }
}
```

The header goes through the `AUTH_HEADER` variable on purpose: on Windows, Claude Desktop splits arguments at spaces, which would break `Bearer nbm_…`.

3. Quit Claude Desktop completely and start it again. The tools appear under the tools icon of the message box.

## Add the skills

Download a folder from [`skills/`](../../skills/), zip it, and upload it under **Settings → Capabilities → Skills**. Start with `nextboards-mcp-workflows`.

## Connectors on claude.ai

Custom connectors on claude.ai sign in with OAuth. The Next Boards MCP server takes MCP keys only, so use Claude Desktop with the set-up above, or Claude Code.
