# AI features

Next Boards works with AI assistants such as Claude, Cursor and VS Code. Some features are available now; others are on the way and this page is updated as each one is released.

## Available now

### MCP server

Connect AI assistants to Next Boards through the Model Context Protocol (MCP). Each person makes an MCP key and chooses which toolsets it opens. The assistant reads and works with their boards as them, within their permissions. Every change it makes is marked "via AI assistant" in the activity and can be undone. See [MCP Server](configuration/mcp-server.md).

### Agent Skills

Ready-made skills teach an AI assistant how to work with Next Boards. They are free, on [GitHub](https://github.com/AppWise-ma/Next-Boards):

| Skill | Use it to |
| --- | --- |
| **nextboards-mcp-workflows** | Work with your boards over the MCP server: daily stand-up, Inbox triage, sprint planning, weekly status report, meeting notes to cards, time sheets |
| **nextboards-migrate** | Move boards from Trello, Asana, Jira, Monday.com, GitHub Projects or a spreadsheet into Next Boards |
| **nextboards-template-builder** | Describe a workflow and get a board template ready to import |
| **nextboards-admin-guide** | Install and configure Next Boards, following this documentation |
| **nextboards-troubleshooting** | Find and fix problems: e-mails not sent, reminders not arriving, a board someone cannot see |

In Claude Code, install all five with `/plugin marketplace add AppWise-ma/Next-Boards`, then `/plugin install next-boards@next-boards`. The skills use the open Agent Skills format, so they also work in Claude.ai (upload a skill folder as a zip under **Settings → Capabilities → Skills**) and in other agents that read that format. Only the first one needs the MCP server; the others use it when it is there.

## What we are working on

### AI-ready documentation

This documentation in formats AI assistants read easily, such as an `llms.txt` index and a plain Markdown copy of every page, so an assistant can answer questions about Next Boards accurately.

### AI help inside Next Boards

Assistance for repetitive, everyday tasks, directly in the Next Boards interface.

## Stay informed

New features are announced in the release changelog and in our news. If you have a use case you would like us to support, open a support ticket from your customer portal and tell us about it.
