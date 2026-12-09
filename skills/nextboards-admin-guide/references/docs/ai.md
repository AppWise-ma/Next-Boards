# AI features

Next Boards works with AI assistants such as Claude, ChatGPT and Gemini. An assistant can read your boards, answer questions about your work, turn notes into cards and write your status reports, in your Joomla site. It acts as you, within your permissions, and every change it makes can be undone.

> **In short**
>
> - Switch on the **MCP Server** app and make an MCP key: the assistant can then work in Next Boards.
> - Install the free **Agent Skills**: they teach the assistant how Next Boards works.
> - You choose what each key may do. Nothing is deleted, and every change can be tried first and undone.

Ready to start? Follow [Get started with AI](working-with-ai/getting-started.md): about ten minutes.

## Available now

### MCP server

MCP (Model Context Protocol) is a standard way for AI assistants to use other software. The [MCP Server](configuration/mcp-server.md) app lets an assistant connect to your site with an **MCP key**. With it, an assistant can:

- turn meeting notes and e-mails into cards with people, dates and checklists;
- prepare your stand-up and tell you what is due;
- triage your Inbox and move cards to the right boards;
- plan a sprint and write the weekly status report;
- create a board from a template and fill it from a brief;
- start and stop timers, log time, and set follow-ups for your clients.

The MCP key is sent in a request header, so it works with tools that let you add an MCP server with a header: Claude Code, Claude Desktop, Gemini CLI, Google Antigravity, Grok Build (formerly Cursor), VS Code, Windsurf and similar. The ChatGPT and Gemini apps add MCP servers that sign in with OAuth, which the MCP Server does not offer yet; with them, use the REST API through an automation tool.

### Agent Skills

Agent Skills are free instruction packs for AI assistants. They teach an assistant the steps and the names Next Boards uses, so it does not guess. There are five: daily board work over the MCP server, moving boards from Trello, Asana, Jira and others, designing board templates, setting Next Boards up, and finding the cause of a problem. Install all five in Claude Code with two commands. See [Agent Skills](agent-skills.md).

### REST API and webhooks

Automation platforms such as Zapier, Make and n8n, and AI agents that do not speak MCP, can use the [REST API](rest-api/getting-started.md), described in an OpenAPI file. They can also react to board events, such as a new card or a completed one, through signed [webhooks](webhooks/setup.md). See the integration guides, starting with [Zapier](integrations/zapier.md), [Make](integrations/make.md) and [n8n](integrations/n8n.md).

## What you can ask

Copy one of these into your AI tool once it is connected:

```text
What is overdue on the Website board, and who has it?
Turn these meeting notes into cards in the To do list.
Prepare my stand-up.
Triage my Inbox.
Write this week's status report for the Marketing Launch board.
Log two hours on #42 and comment that the draft is ready.
```

More, by task, in the **Working with AI** guides:

| Guide | What it covers |
|---|---|
| [Get started](working-with-ai/getting-started.md) | Switch on the app, make a key, connect Claude Code, install the skills |
| [Meeting notes to cards](working-with-ai/notes-to-cards.md) | Action points to cards with owners and dates |
| [Plan a project](working-with-ai/plan-a-project.md) | A new board from a template or your own design |
| [Your day with AI](working-with-ai/daily-work.md) | Stand-up, My Tasks, the Planner, keeping cards up to date |
| [Inbox triage](working-with-ai/inbox-triage.md) | Empty your Inbox into the right boards |
| [Sprints and status reports](working-with-ai/sprints-and-reports.md) | Sprint planning, weekly reports, board statistics |
| [Time and clients](working-with-ai/time-and-clients.md) | Timers, timesheets, client follow-ups |
| [Safety and control](working-with-ai/safety-and-control.md) | Keys, dry runs, undo, stopping an assistant |

## What we are working on

- **AI-ready documentation:** this documentation as an `llms.txt` index and a plain Markdown copy of every page, so assistants answer questions about Next Boards accurately.
- **AI help inside Next Boards:** help with repetitive, everyday tasks, directly in the Next Boards screens.

New features are announced in the changelog and in our news. Have a use case you would like us to support? Open a support ticket from your customer portal and tell us about it.

## See also

- [Get started with AI](working-with-ai/getting-started.md)
- [MCP Server](configuration/mcp-server.md)
- [Agent Skills](agent-skills.md)
- [REST API: getting started](rest-api/getting-started.md)
- [Setting up webhooks](webhooks/setup.md)
