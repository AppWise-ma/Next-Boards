# Next Boards in Codex

The Codex CLI, the Codex editor extension and the Codex app read MCP servers from one file, `~/.codex/config.toml`.

## Add the server

Add this to `~/.codex/config.toml`:

```toml
[mcp_servers.nextboards]
url = "https://www.example.com/index.php?option=com_nextboards&task=mcp.handle&format=json"
http_headers = { "Authorization" = "Bearer nbm_your_key" }
```

To keep the key out of the file, put it in an environment variable instead:

```toml
[mcp_servers.nextboards]
url = "https://www.example.com/index.php?option=com_nextboards&task=mcp.handle&format=json"
bearer_token_env_var = "NEXTBOARDS_MCP_KEY"
```

Or from a terminal: `codex mcp add nextboards --url "<address>" --bearer-token-env-var NEXTBOARDS_MCP_KEY`.

Start Codex again and type `/mcp`: **nextboards** should be listed.

Source: [Codex MCP documentation](https://learn.chatgpt.com/docs/extend/mcp?surface=cli).
