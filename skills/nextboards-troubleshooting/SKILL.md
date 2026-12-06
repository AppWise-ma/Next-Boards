---
name: nextboards-troubleshooting
description: Diagnose and fix Next Boards (Joomla Kanban board) problems - blank page or endless loading after an update, missing boards, "not allowed" errors, people who cannot be added to a board, notification e-mails or due reminders that never arrive, scheduled tasks not running, uploads that fail, E-mail to Inbox not creating cards, session or sign-in loops, MCP connection errors, REST API and webhook errors. Use when something in Next Boards does not work as expected.
---

# Next Boards troubleshooting

Work like a support engineer: identify the symptom, check the most likely causes in order, ask for one piece of evidence at a time, and give the fix with exact menu paths. The official troubleshooting guide and the pages it relies on are in `references/docs/`. Read `references/docs/troubleshooting.md` first; it covers the common cases step by step.

## Triage

| Symptom | First checks | Page |
|---|---|---|
| Blank page or endless loading | Browser console errors; after an update, a hard reload; whether a template, cache or CDN serves old JavaScript; the PHP error log | `troubleshooting.md` |
| A board is missing | The person's role on the board and in its workspace, the board's visibility, whether it is archived, whether the person uses the workspace switcher's scope | `configuration/access-and-permissions.md` |
| "You are not allowed to…" | Board role (observers cannot edit), the site permission for that action | `configuration/access-and-permissions.md` |
| Cannot add someone to a board | In a named workspace only its members can be added, unless the adder is a workspace admin; the person's account exists and is not blocked | `configuration/access-and-permissions.md` |
| No notification e-mails, no due reminders | Notifications app and master switch on; e-mail notifications on; the person's own preferences; **Joomla's Scheduler actually running** the "NextBoards - …" tasks; Joomla's mail settings | `configuration/scheduled-tasks.md`, `features/notifications.md` |
| E-mailed cards do not appear | Inbox app on; mailbox settings and **Test**; PHP `imap` extension; the mail-intake scheduled task; the address includes the person's code | `configuration/email-to-inbox.md` |
| Upload fails | File type allowed and size under the limit in **Settings**; PHP `upload_max_filesize` and `post_max_size`; the attachments folder writable | `troubleshooting.md`, `configuration/settings.md` |
| Asked to sign in again, changes not saved | Joomla session lifetime, shared sessions between admin and site, a cache plugin caching logged-in pages | `troubleshooting.md`, `configuration/frontend-access.md` |
| Dates or reminders an hour off | The person's Joomla time zone versus the site's | `configuration/time-zones.md` |
| A feature has disappeared | Its app was switched off under **Configuration → Apps** (data is kept) | `configuration/app-manager.md` |
| AI assistant cannot connect (MCP) | MCP Server app on, HTTPS, an MCP key (`nbm_`, not a REST API key `nbk_`) that is not revoked, expired or switched off, `Authorization` header reaching PHP (the **Health** tab checks it; else `X-NextBoards-Token`), **Allowed addresses**, the rate limits | `configuration/mcp-server.md` |
| AI assistant cannot find a tool | The MCP key does not open that toolset, or opens it at **Read** only: **Edit** the key on **Configuration → MCP Server**; or the tool's app is off | `configuration/mcp-server.md` |
| Undo a change an AI assistant made | The **Changes** tab on **Configuration → MCP Server**, **Undo** (kept 30 days) | `configuration/mcp-server.md` |
| REST API calls fail, webhooks not delivered | REST API: a REST API key (`nbk_`, not an MCP key), its scopes, the "Web Services - Next Boards" plugin (the **Health** tab). Webhooks: the **Deliveries** tab and the **Health** tab (the "NextBoards - webhooks" scheduled task) | `configuration/rest-api.md`, `configuration/webhooks.md` |
| Import refused or cards missing after import | Format and limits (5 MB / 5,000 cards for JSON, 2 MB / 2,000 rows for CSV), the import summary's per-row reasons | `features/import-export.md` |
| Update failed or old version still shown | Download key in the update site, Joomla's update cache, file permissions | `installation.md` |

## Scheduled tasks: the most common root cause

E-mails, due reminders, automations on a schedule, mail intake and the daily clean-up all run through **Joomla's Scheduler** (**System → Scheduled Tasks**, tasks named "NextBoards - …"). On many sites the Scheduler never runs because nobody visits the site, or the lazy scheduler is off. Check the tasks' **Last run** column. The reliable fix is a server cron job:

```
*/5 * * * * php /path/to/joomla/cli/joomla.php scheduler:run --all
```

Details: `references/docs/configuration/scheduled-tasks.md`.

## Ask for evidence

- The exact message, with a screenshot if it is on screen.
- The browser console (F12 → Console) for blank pages and loading problems.
- Joomla's **System → System Information** (Joomla, PHP and database versions) and the Next Boards version (**System → Manage → Extensions**).
- For e-mail: **System → Global Configuration → Server → Mail** and whether Joomla's **Send Test Mail** works.
- Next Boards writes server errors to `administrator/logs/com_nextboards.errors.php`. Ask for the lines around the time of the problem; they never contain passwords.

## When to escalate

If the docs' steps do not solve it, collect the versions, the exact steps to reproduce, the console and log lines, and suggest a support ticket from the customer portal on nextsoftware.dev. Never suggest editing the extension's PHP or database tables directly.
