# Agent Skills

Agent Skills teach an AI assistant how to work with Next Boards. A skill is a folder with instructions, reference material and sometimes small scripts; the assistant reads it when your request needs it. With them, an assistant such as Claude follows the same steps and the same names as this documentation, instead of guessing.

The skills are free, under the GPL licence, on [GitHub](https://github.com/AppWise-ma/Next-Boards). They use the open [Agent Skills](https://agentskills.io) format, so they work in Claude Code, Claude.ai and Claude Desktop, and in other agents that read that format.

---

## The five skills

| Skill | Use it to | Needs the MCP server |
| --- | --- | --- |
| **nextboards-mcp-workflows** | Work with your boards: daily stand-up, Inbox triage, sprint planning, weekly status report, meeting notes to cards, time sheets | Yes |
| **nextboards-migrate** | Move boards from Trello, Asana, Jira, Monday.com, GitHub Projects, ClickUp or any spreadsheet into Next Boards | No |
| **nextboards-template-builder** | Describe a workflow and get a board template ready to import: lists with WIP limits, labels, custom fields, checklists and sample cards | No |
| **nextboards-admin-guide** | Install and configure Next Boards: workspaces, permissions, apps, scheduled tasks, E-mail to Inbox, languages, the MCP server, the REST API and webhooks | No |
| **nextboards-troubleshooting** | Find and fix problems: e-mails not sent, reminders not arriving, a board someone cannot see, upload errors, a blank page after an update | No |

The skills that work without the MCP server use it when it is there: the migrate skill, for example, checks the imported board with it.

### What you can ask

- **mcp-workflows**: "What is overdue on the Website board?", "Turn these meeting notes into cards on the Marketing Launch board", "Write this week's status report", "Plan next sprint from the backlog".
- **migrate**: "Move my Trello board to Next Boards" (give it the Trello JSON export), "Import this Asana CSV into the Product Roadmap board".
- **template-builder**: "Make a board for our hiring process", "A content calendar board with a review step and a publish date field".
- **admin-guide**: "How do I let site users see their boards without access to the administrator?", "Set up E-mail to Inbox with our Gmail mailbox".
- **troubleshooting**: "Due reminders never arrive", "Since the update the board page stays blank".

## Install

### Claude Code

Add the marketplace and install the plugin; it installs all five skills:

```bash
/plugin marketplace add AppWise-ma/Next-Boards
/plugin install next-boards@next-boards
```

### Claude.ai and Claude Desktop

Download a skill folder from the `skills/` folder on [GitHub](https://github.com/AppWise-ma/Next-Boards), zip it, and upload it in **Settings → Capabilities → Skills**. Do this for each skill you want.

### Other agents

Copy the skill folders you want into your agent's skills folder, for example `.claude/skills/` or `.agents/skills/`, or the folder your tool documents.

## Connect your site

The **nextboards-mcp-workflows** skill works on your real boards, so the assistant must reach your site through the [MCP Server](configuration/mcp-server.md):

1. Switch on the **MCP Server** app in **Configuration → Apps**.
2. Make an MCP key on **Configuration → MCP Server** and choose which toolsets it opens. **Work on cards** is a good start for this skill.
3. Add the server to your AI tool with the set-up shown on the **Connect** tab.

The assistant then acts as you, with your permissions, and every change it makes can be undone on the **Changes** tab.

## Scripts

The migrate and template-builder skills include small Python scripts that convert exports and check a board file before you import it. The assistant runs them on your computer, so it needs Python 3 where it runs. Claude Code and Claude.ai can run them; with other agents, check that they can run local scripts.

## Requirements

- Next Boards 6.1.0 or later for the MCP workflows. The other skills work with any Next Boards 6.x version.
- For the MCP workflows, your site served over HTTPS (plain HTTP only on a local `localhost` or `.test` development site).

## Updates

New versions of the skills are published on GitHub. In Claude Code, update the plugin from its marketplace; elsewhere, download the folders again.

## See also

- [AI features](ai.md)
- [MCP Server](configuration/mcp-server.md)
- [Import & export](features/import-export.md)
