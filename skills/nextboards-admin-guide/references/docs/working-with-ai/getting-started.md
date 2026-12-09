# Get started with AI

Connect an AI assistant to Next Boards in about ten minutes, so it can read your boards, answer questions about your work and update cards for you. This page uses Claude Code; other AI tools work the same way with their own set-up.

> **What you need**
>
> - Next Boards 6.1.0 or later, on a site served over HTTPS.
> - A Joomla account that can open Next Boards.
> - An AI tool that can add an MCP server with a header: Claude Code, Claude Desktop, Gemini CLI, Google Antigravity, Grok Build (formerly Cursor), VS Code, Windsurf or similar.

Two words first:

- **MCP** (Model Context Protocol) is a standard way for AI assistants to use other software. Next Boards has an MCP server: the assistant calls it to read and change your boards and cards.
- **Agent Skills** are instruction packs for the assistant. They teach it the steps and the names Next Boards uses, so it does not guess.

> **ChatGPT and the Gemini app** add MCP servers that sign in with OAuth, which the Next Boards MCP server does not offer yet. With them, use the [REST API](../rest-api/getting-started.md) through an automation tool such as [Zapier](../integrations/zapier.md) or [n8n](../integrations/n8n.md).

## Step 1: switch on the MCP Server app

1. In Next Boards, open **Configuration → Apps**. You need a Super User or someone allowed to manage the apps.
2. Find **MCP Server** and switch it on. It is off on a new site.
3. Click **Save**.

## Step 2: make an MCP key

The key is what lets the assistant in. It acts as you, and can never do more than you may do in Next Boards.

1. Open **Configuration → MCP Server**.
2. On the **Keys** tab, click **New key**.
3. Give it a name, for example `Claude on my laptop`.
4. Under **What the assistant may use**, click the quick choice **Work on cards**: **Cards**, **My work** and **Change history** at **Read & write**, everything else at **Read**.
5. **Expires**: keep **in 90 days**.
6. Click **Make key**.
7. Copy the key now. It starts with `nbm_` and is shown only once. Then click **I have copied it**.

![The New MCP key dialog: a name, the quick choices Read only, Work on cards and Everything I may, and a row per toolset set to Off, Read or Read & write with its tools listed](../images/mcp-key-new@2x.png)

Keep the key as safe as a password: anyone who has it can act as you within what the key opens.

## Step 3: add the server to Claude Code

1. Open the **Connect** tab. It has a ready-made set-up for the most used AI tools, with your site's address filled in.
2. Copy the Claude Code command, put your key in place of the placeholder and run it in a terminal. It looks like this:

```text
claude mcp add --transport http nextboards "https://www.example.com/index.php?option=com_nextboards&task=mcp.handle&format=json" --header "Authorization: Bearer nbm_YOUR_KEY"
```

3. Start Claude Code and type `/mcp`. **nextboards** should be listed as connected.

## Step 4: install the skills

In Claude Code, type:

```text
/plugin marketplace add AppWise-ma/Next-Boards
/plugin install next-boards@next-boards
```

This installs the five Next Boards skills from the [Next Boards repository on GitHub](https://github.com/AppWise-ma/Next-Boards). What each one does, and how to install them in other tools: [Agent Skills](../agent-skills.md).

## Step 5: your first asks

Start with something that only reads, so you can see how it works:

```text
Who am I in Next Boards, and what may this key do?
List my boards and how many open cards each has.
What is overdue for me this week?
```

Then try a first change. The assistant shows you what it will do and waits for your go-ahead before it saves anything:

```text
Add a card "Book the venue" to the To do list of the Event board,
due next Friday, assigned to me. Show me first.
```

Many AI tools also show the server's ready-made prompts as commands: **Daily stand-up**, **Weekly status report**, **Triage my Inbox**, **Plan a sprint** and **Meeting notes to cards**.

Next steps:

- [Meeting notes to cards](notes-to-cards.md): from notes to cards with owners and dates.
- [Your day with AI](daily-work.md): stand-up, My Tasks and the Planner.
- [Sprints and status reports](sprints-and-reports.md): plan a sprint, write the weekly report.

## Check and undo

- Ask for a **dry run** when you are unsure: "Do a dry run first." The assistant then sees exactly what would happen, and nothing is saved or sent.
- Every change is listed on the **Changes** tab of the MCP Server page, with an **Undo** button, for 30 days. You can also ask: "Undo your last change."
- Every change appears in the board's activity under your name, followed by **via AI assistant**.
- Nothing is deleted through the assistant. It can archive a card, and an archived card can be restored.

![A card window whose activity shows a due date change and three checklist items added by Maya Chen via AI assistant](../images/ai-activity@2x.png)

More in [Safety and control](safety-and-control.md).

## If it does not connect

| Problem | What to do |
|---|---|
| "Missing MCP key" or "Invalid API key" | Copy the whole key again (52 characters, starting with `nbm_`). Some hosts drop the `Authorization` header: the **Health** tab tells a Super User. Then send the key in an `X-NextBoards-Token` header instead |
| "This is a REST API key" | The key starts with `nbk_`. Make an MCP key on the MCP Server page |
| "The MCP server is not available" | The MCP Server app is off. Switch it on in **Configuration → Apps** |
| "HTTPS is required" | Use your site's `https://` address |
| A tool is missing | The key does not open that toolset, or opens it at **Read** only, or the app it belongs to is off. Click **Edit** on the key |

All messages: [MCP Server troubleshooting](../configuration/mcp-server.md#troubleshooting).

## See also

- [MCP Server](../configuration/mcp-server.md): keys, settings and every tool
- [Agent Skills](../agent-skills.md)
- [AI features](../ai.md)
- [Safety and control](safety-and-control.md)
