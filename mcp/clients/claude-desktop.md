# Next Boards in Claude (desktop app and claude.ai)

Claude adds a remote MCP server as a **custom connector**, on claude.ai and in the desktop app. A connector can sign in with an API key, so it takes a Next Boards MCP key directly: no bridge and no Node.js needed.

Claude connects to your site from the internet, so the site must be online over HTTPS. A local test site (`localhost`, `.test`) does not work here: use [Claude Code](claude-code.md) for that.

## Add the server

1. In Claude, open **Customize → Connectors** and choose **Add custom connector**.
2. Give it a name, for example `Next Boards`, and paste your site's MCP server address:
   `https://www.example.com/index.php?option=com_nextboards&task=mcp.handle&format=json`
3. Under **Sign-in method**, choose **API key**.
4. Under **Send as**, choose **Authorization: Bearer** (Claude adds the word `Bearer` itself) and paste your MCP key (`nbm_…`).
5. Save. The Next Boards tools appear under the tools icon of the message box.

On Team and Enterprise plans the owner adds the connector and everyone shares the key entered there, so it acts as that key's owner. Give each person their own key in Claude Code or another client when you need changes recorded under their name.

Source: [Getting started with custom connectors using remote MCP](https://support.claude.com/en/articles/11175166-getting-started-with-custom-connectors-using-remote-mcp).

## Add the skills

Download a folder from [`skills/`](../../skills/), zip it, and upload it under **Settings → Capabilities → Skills**. Start with `nextboards-mcp-workflows`.
