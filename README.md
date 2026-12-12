# Next Boards: AI tools for the Joomla Kanban board

**Next Boards** is a Kanban project and task board for Joomla 4, 5 and 6. It gives a team Trello-style boards, lists and cards inside their own Joomla site. The package also includes workspaces, a personal Inbox, My Tasks, a Planner, automations, custom fields, time tracking, clients and client review.

This repository holds the **AI tooling** for Next Boards: its MCP server set-up and ready-made Agent Skills. With them, your AI assistant can work with your boards. The Next Boards extension itself is sold and downloaded at **[nextsoftware.dev](https://www.nextsoftware.dev/joomla-extensions/next-boards)**. Try it first on the [live demo](https://demo-nextboards.nextsoftware.dev/).

![The Next Boards Kanban board in Joomla: lists with cards showing labels, priorities, due dates, checklists and assignees](assets/next-boards-kanban.png)

> Ask your AI assistant "what is overdue on the Website board?", "turn these meeting notes into cards", "write this week's status report for the Sprint board" or "move my Trello board to Next Boards". It does the work in your Joomla site, as you, within your permissions.

---

## What is in here

| Folder | What it is |
|---|---|
| [`mcp/`](mcp/README.md) | How to connect each AI client to your site's Next Boards MCP server (Claude Code, Claude, Codex, Gemini CLI, Google Antigravity, Grok Build, VS Code, Devin Desktop, and others) |
| [`skills/`](skills/) | Agent Skills that teach an assistant to work with Next Boards (see below) |
| [`docs/tools.md`](docs/tools.md) | Every MCP tool and prompt, with its arguments |
| [`schemas/`](schemas/) | The board JSON format (JSON Schema) and the cards CSV format, for imports and templates |
| [`examples/`](examples/) | Board templates you can import as they are |
| [`.claude-plugin/`](.claude-plugin/) | Makes this repository a Claude Code plugin marketplace |

## Skills

| Skill | Use it to |
|---|---|
| [`nextboards-mcp-workflows`](skills/nextboards-mcp-workflows/SKILL.md) | Work with your boards over MCP: daily stand-up, Inbox triage, sprint planning, weekly status report, meeting notes to cards, time sheets |
| [`nextboards-migrate`](skills/nextboards-migrate/SKILL.md) | Move boards from Trello, Asana, Jira, Monday.com, GitHub Projects or any spreadsheet into Next Boards |
| [`nextboards-template-builder`](skills/nextboards-template-builder/SKILL.md) | Describe a workflow and get a board template ready to import: lists, labels, custom fields, checklists, sample cards |
| [`nextboards-admin-guide`](skills/nextboards-admin-guide/SKILL.md) | Install and configure Next Boards: workspaces, permissions, apps, scheduled tasks, e-mail to Inbox, languages, the MCP server, the REST API and webhooks |
| [`nextboards-troubleshooting`](skills/nextboards-troubleshooting/SKILL.md) | Find and fix problems: e-mails not sent, reminders not arriving, a board someone cannot see, upload errors, a blank page after an update |

Skills follow the open [Agent Skills](https://agentskills.io) format, a folder with a `SKILL.md`, so they work in Claude Code, Claude.ai and any agent that reads that format.

## Install

### Claude Code (plugin)

```
/plugin marketplace add AppWise-ma/Next-Boards
/plugin install next-boards@next-boards
```

This installs all five skills. Then connect your site (next section).

### Claude.ai and Claude Desktop

Download a skill folder from [`skills/`](skills/), zip it, and upload it in **Settings → Capabilities → Skills**.

### Other agents

Copy the skill folders you want into your agent's skills directory (for example `.claude/skills/`, `.agents/skills/` or the folder your tool documents).

## Connect your site (MCP)

1. In Joomla, switch on the **MCP Server** app: **Next Boards → Configuration → Apps**.
2. Open **Configuration → MCP Server**. On the **Keys** tab, click **New key**, choose which toolsets the assistant may use (**Off**, **Read** or **Read & write**, or a quick choice such as **Read only** or **Work on cards**), click **Make key**, and copy the key. It starts with `nbm_` and is shown once.
3. Add the server to your AI client. For Claude Code:

   ```
   claude mcp add --transport http nextboards "https://www.example.com/index.php?option=com_nextboards&task=mcp.handle&format=json" --header "Authorization: Bearer nbm_your_key"
   ```

Set-up for every client is in [`mcp/`](mcp/README.md). The key acts as you: the assistant sees only your boards, can do only what you may do, and gets only the tools of the toolsets the key opens. Every change it makes is shown in the board's activity as "via AI assistant", and can be undone on the **Changes** tab of the MCP Server page.

## Requirements

- Next Boards **6.1.0** or later on Joomla 4.4, 5 or 6, PHP 8.1+, MySQL or MariaDB
- The site served over HTTPS (plain HTTP works only on `localhost` and `.test` development sites)
- The skills that do not use MCP (migrate, template builder, admin guide, troubleshooting) work with any Next Boards 6.x version

## Links

- Product page and download: [nextsoftware.dev/joomla-extensions/next-boards](https://www.nextsoftware.dev/joomla-extensions/next-boards)
- Live demo: [demo-nextboards.nextsoftware.dev](https://demo-nextboards.nextsoftware.dev/)
- Documentation: [nextsoftware.dev/documentation/next-boards](https://www.nextsoftware.dev/documentation/next-boards), including the [MCP Server](https://www.nextsoftware.dev/documentation/next-boards/configuration/mcp-server) page
- Changelog: [nextsoftware.dev/changelogs/next-boards](https://www.nextsoftware.dev/changelogs/next-boards)
- Joomla Extensions Directory: [Next Boards on the JED](https://extensions.joomla.org/extension/next-boards/)
- Support: open a ticket from your customer portal on nextsoftware.dev

## License

The contents of this repository (skills, scripts, schemas, examples and documentation) are released under the GNU General Public License v2.0, see [LICENSE](LICENSE). Next Boards itself is a commercial Joomla extension by NextSoftware, a brand of AppWise.
