# Next Boards in Claude Code

[Claude Code](https://claude.com/claude-code) connects to remote MCP servers directly.

## Add the server

In a terminal, with your own address and MCP key:

```
claude mcp add --transport http nextboards "https://www.example.com/index.php?option=com_nextboards&task=mcp.handle&format=json" --header "Authorization: Bearer nbm_your_key"
```

Add `--scope user` to use it in every project, or `--scope project` to share it with your team through `.mcp.json` (then keep the key out of the file, see below).

Check it with `/mcp` inside Claude Code: `nextboards` should be listed as connected, with its tools.

## Keep the key out of a shared file

For a project-wide `.mcp.json`, read the key from an environment variable:

```json
{
  "mcpServers": {
    "nextboards": {
      "type": "http",
      "url": "https://www.example.com/index.php?option=com_nextboards&task=mcp.handle&format=json",
      "headers": { "Authorization": "Bearer ${NEXTBOARDS_MCP_KEY}" }
    }
  }
}
```

and set `NEXTBOARDS_MCP_KEY` in each person's own environment. Each person uses their own MCP key, so each acts as themselves.

## Add the skills

```
/plugin marketplace add AppWise-ma/Next-Boards
/plugin install next-boards@next-boards
```

## Try it

- "What is assigned to me and due this week?"
- "Read the Website board and tell me what is blocked."
- "Turn these notes into cards on the Marketing board: …"
- Use the server's prompts: type `/` and look for `mcp__nextboards__weekly_report`, `mcp__nextboards__daily_standup` and the others.
