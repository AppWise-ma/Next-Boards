---
name: nextboards-admin-guide
description: Set up and configure Next Boards, the Kanban project and task board for Joomla - installation and updates, workspaces, site permissions and board roles, the App Manager, settings, scheduled tasks, e-mail notifications, E-mail to Inbox, frontend (site) access, languages, time zones, the MCP server, the REST API and webhooks. Answers from the official Next Boards documentation. Use when a Joomla admin or user asks how to install, configure, enable or use a Next Boards feature.
---

# Next Boards admin guide

Answer from the official documentation in `references/docs/`. Read the page that matches the question before answering, and quote UI labels exactly as written there (in **bold**). If the docs do not cover something, say so and suggest a support ticket from the customer portal on nextsoftware.dev. Do not invent menu paths or settings.

## Where things are

| Topic | Page |
|---|---|
| What Next Boards is, all features | `references/docs/index.md`, `references/docs/features.md` |
| Install, update, uninstall, requirements | `references/docs/installation.md` |
| First board in five minutes | `references/docs/getting-started.md` |
| Who can do what: site permissions, workspace roles, board roles, visibility | `references/docs/configuration/access-and-permissions.md` |
| Switching features on and off | `references/docs/configuration/app-manager.md` |
| Site-wide settings | `references/docs/configuration/settings.md` |
| Per-board settings | `references/docs/configuration/board-settings.md` |
| Scheduled tasks (e-mail queue, reminders, clean-up, automations, mail intake) | `references/docs/configuration/scheduled-tasks.md` |
| Next Boards on the public site (menu item, users without backend access) | `references/docs/configuration/frontend-access.md` |
| E-mail to Inbox (IMAP / POP3 mailbox) | `references/docs/configuration/email-to-inbox.md` |
| Languages and right-to-left | `references/docs/configuration/languages.md` |
| Time zones | `references/docs/configuration/time-zones.md` |
| MCP server and MCP keys for AI assistants | `references/docs/configuration/mcp-server.md` |
| REST API and REST API keys | `references/docs/rest-api/` (getting started, conventions, endpoints, examples, troubleshooting) |
| Webhooks | `references/docs/webhooks/` (setup, payload, signatures) |
| AI features | `references/docs/ai.md` |
| Working with an AI assistant (connect, task guides, safety and undo) | `references/docs/working-with-ai/*.md` |
| Connecting other services (Zapier, Make, n8n, Slack, Google Sheets, calendars, importing from Trello, Asana, Jira) | `references/docs/integrations/*.md` |
| Workspaces | `references/docs/features/workspaces.md` |
| Notifications and e-mail | `references/docs/features/notifications.md` |
| Import and export (JSON, CSV) | `references/docs/features/import-export.md` |
| Offline use and installing the app (PWA), phone app | `references/docs/features/offline-and-pwa.md`, `references/docs/features/phone-app.md` |
| Each feature (boards, cards, Kanban, views, automation, custom fields, Inbox, My Tasks, Planner, time tracking, clients, client review, reports, shortcuts) | `references/docs/features/*.md` |
| Common questions and problems | `references/docs/faq.md`, `references/docs/troubleshooting.md` |

## Key facts to get right

- **Requirements**: Joomla 4.4, 5 or 6; PHP 8.1 or later; MySQL or MariaDB. Installed as one package (`pkg_nextboards`) with the component and its plugins.
- **Two layers of access**: *site permissions* (roles such as "Board creator" or "Workspace manager", given to users or Joomla groups) decide who may create boards and workspaces; *workspace and board roles* (admin, member, observer) and the board's *visibility* (private, workspace, public) decide who sees and edits each board. Super Users can do everything.
- **Apps**: many features are apps under **Configuration → Apps** and can be switched off; their data is kept. Several are off on a new site (Clients, Time tracking, Client review, MCP Server, the installable app).
- **Scheduled tasks** need Joomla's Scheduler to run (the web trigger or a cron job calling `cli/joomla.php scheduler:run`). Without it, notification e-mails and due reminders are not sent.
- **Frontend**: a menu item of type **Boards** puts Next Boards on the public site; users then need no backend access at all.
- **Times**: each person sees dates in their own Joomla time zone; dates without a time never shift.
- **Keys**: the MCP server takes MCP keys (`nbm_`, made on **Configuration → MCP Server**, a level per toolset); the REST API takes REST API keys (`nbk_`, made on **Configuration → REST API**, with scopes). A key of one kind is refused by the other.

## How to answer

1. Find the page, read the relevant section.
2. Give the steps as a short numbered list with the exact menu path, then the one or two caveats that matter.
3. For "why can't X see / do Y" questions, walk the access layers in order: is the app on → does the person hold the site permission → their role in the workspace and on the board → the board's visibility. For deeper diagnosis, use the `nextboards-troubleshooting` skill.
4. If the Next Boards MCP tools are connected, you can check facts on the live site (`whoami` shows which apps are on; `boards_list` and `board_get` show visibility and members), but you cannot change settings over MCP. `whoami` also shows which toolsets the MCP key opens.
