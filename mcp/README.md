# Connect an AI client to Next Boards (MCP)

Next Boards 6.1.0 and later include an **MCP server**: an endpoint of your own Joomla site that AI clients reach with the [Model Context Protocol](https://modelcontextprotocol.io). It is a remote server (Streamable HTTP), so nothing has to be installed next to the AI client.

## 1. Switch it on

In Joomla, open **Next Boards → Configuration → Apps** and switch on **MCP Server**. It is off on a new site.

## 2. Make an MCP key

Open **Configuration → MCP Server**. On the **Keys** tab, click **New key**:

- **Name**: which assistant uses it, for example "Claude on my laptop".
- **What the assistant may use**: set each toolset to **Off**, **Read** or **Read & write**. **Read** opens the toolset's read tools; **Read & write** opens all of them. A quick choice sets them all at once:
  - **Read only**: every toolset at **Read**.
  - **Work on cards**: **Cards**, **My work** and **Change history** at **Read & write**, the rest at **Read**.
  - **Everything I may**: every toolset at the highest level you may use.
- **Expires**: in 30 days, in 90 days, in a year, or never.

Click **Make key**. The key (`nbm_` followed by 48 characters) is shown **once**. Copy it straight away, together with the ready-made set-up for your AI tool shown under it, then click **I have copied it**.

The toolsets are:

| Toolset | Read | With Read & write |
|---|---|---|
| Account and search | who you are, your time zone and today's date; search workspaces, boards and cards | |
| Boards | workspaces, boards, a whole board, board templates, activity, board statistics | create a board from a template |
| Cards | a card in full | create, change, move, complete and archive cards, comment, add a checklist, tick an item |
| My work | My Tasks, your Inbox, your notifications, the Planner | add to your Inbox |
| Time tracking | your running timer, the Time report | start and stop a timer, log time |
| Clients | the client list, a client's page | add a follow-up |
| Change history | the changes made with your keys | undo one of them |

A toolset you cannot use is greyed out: its app is off, or you lack the permission. A person can hold up to 20 live MCP keys.

MCP keys work only on the MCP server. The REST API has its own keys (`nbk_`), and a key of one kind is refused by the other.

## 3. Add the server to your client

Your server address is shown on the **Keys** tab. It looks like this:

```
https://www.example.com/index.php?option=com_nextboards&task=mcp.handle&format=json
```

The client sends the key in a header with every request:

```
Authorization: Bearer nbm_your_key
```

The **Connect** tab gives the set-up for each client with your address filled in. Step-by-step set-up:

- [Claude Code](clients/claude-code.md)
- [Claude (desktop app and claude.ai)](clients/claude-desktop.md)
- [Codex](clients/codex.md)
- [Gemini CLI](clients/gemini-cli.md)
- [Google Antigravity](clients/antigravity.md)
- [Grok Build (formerly Cursor)](clients/grok-build.md)
- [VS Code (GitHub Copilot)](clients/vscode.md)
- [Devin Desktop (formerly Windsurf)](clients/devin.md)
- [Other clients](clients/other.md)

## What the assistant can do

See [the tool reference](../docs/tools.md). A tool the key does not open is not offered at all: at **Read** only the toolset's read tools are offered. Tools of an app that is switched off are not offered either.

The assistant **acts as you**. It sees only the boards you see and can do only what your Next Boards permissions allow, and only with the tools the key opens. Automations and notifications run as if you had made the change yourself, and the board's activity shows each change under your name, followed by "via AI assistant".

Nothing is deleted for good through MCP: cards are archived and can be restored. Every write tool takes `dry_run` (preview, nothing saved) and answers a `change_id`. The **Changes** tab on the MCP Server page lists what assistants changed with your keys, with **Undo**; an assistant can do the same with `changes_list` and `change_undo`. Changes are kept for 30 days.

## Change, switch off or revoke a key

- **Edit** renames a key or changes its toolsets. The key itself stays the same, so the assistant keeps working with the new choice.
- To stop a key for a while, click **Edit** and switch off **Switched on**.
- **Revoke** stops it for good. Every assistant that uses it loses access at once.

A key also stops working when its owner's Joomla account is blocked or deleted, and while the MCP Server app is switched off.

## Security

- Only a fingerprint (SHA-256) of each key is stored on the site. The key itself is shown once.
- The server answers only over HTTPS (plain HTTP only on `localhost` and `.test` sites) and refuses requests from other web pages.
- Limits, set by a Super User on the **Settings** tab (defaults shown): **Requests per minute** 600 and **Changes per minute (write tools)** 120, per key (0 = no limit). After 30 wrong keys from one address within 10 minutes, that address is refused until the time is over. **Allowed addresses** can limit the server to some addresses or ranges.

## When it does not work

| Message | What to do |
|---|---|
| `Missing MCP key` | The `Authorization` header did not reach Joomla. Some hosts strip it (the **Health** tab tells you): send the key in an `X-NextBoards-Token: nbm_…` header instead. |
| `Invalid API key.` | The key was not copied in full (it has 52 characters and starts with `nbm_`), or it belongs to another site. |
| `This is a REST API key` | The key starts with `nbk_` and was made for the REST API. Make an MCP key on the MCP Server page. |
| `This key was revoked` / `This key has expired` | Make a new key on the MCP Server page. |
| `This key is switched off` | Its owner switches it on again with **Edit**. |
| `The MCP server is not available` | The MCP Server app is switched off. A Super User switches it on under **Configuration → Apps**. |
| `HTTPS is required.` | Use the site's `https://` address. |
| `This address may not use the MCP server` | A Super User set **Allowed addresses** in **Settings**, and your address is not in the list. |
| `Too many requests` | The key went over its rate limit, or the address sent too many wrong keys. Wait the number of seconds the message gives. |
| The assistant cannot find a tool | The key does not open that toolset, or opens it at **Read** only. Click **Edit** on the key and raise the level. |
| A board is missing | The assistant sees what you see. If you cannot open the board in Next Boards either, ask a board admin to add you. |
