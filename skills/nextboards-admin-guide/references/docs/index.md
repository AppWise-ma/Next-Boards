# Next Boards

Next Boards is a Kanban project and task board for Joomla, in the style of Trello. It runs on Joomla 4.4, 5 and 6. Teams plan work on boards of lists and cards, inside the Joomla site they already have, with the user accounts they already have.

![A Next Boards board in Kanban view with four lists of cards, labels, due dates and member avatars](images/kanban-board.png)

## What It Does

You create a board for a project, split it into stages such as To Do, In Progress and Done, and add a card for each piece of work. Cards move from stage to stage as the work advances. A card holds everything about its task: a description, people, dates, labels, checklists, files, comments and its full history.

The same board can be read as a Kanban board, a sortable list, a calendar or a roadmap timeline. Around the boards, each person has a private Inbox for quick notes, a Planner for their week, and a My Tasks page with everything assigned to them. Routine steps can be automated with rules and buttons.

Next Boards runs in the Joomla administrator and on the public side of your site, and opens as a dedicated app on phones. Your data stays in your own Joomla database.

## Key Features

- **Plan the work:** boards, workspaces, Kanban, cards and custom fields, also shown as a list, calendar or roadmap
- **Organise your own day:** a private Inbox, a Planner and My Tasks, with automation for routine steps
- **Run it on your site:** roles and permissions, notifications, reports, a phone app and optional offline use

See the [full feature list](features.md).

## Requirements

| Requirement | Value |
|---|---|
| Joomla | 4.4, 5.x or 6.x |
| PHP | 8.1 or newer |
| Database | MySQL or MariaDB, in a version your Joomla release supports. PostgreSQL is not supported. |
| HTTPS | Recommended; required for the installable app and offline use |
| PHP `imap` extension | Only for E-mail to Inbox |
| Browser | A current version of Chrome, Edge, Firefox or Safari |

## What's Included

One package, `pkg_nextboards`, installs:

- **Next Boards** (component): the application, in the administrator and on the site.
- **Task - Next Boards** (plugin): sends e-mails and reminders, runs scheduled automations, reads the Inbox mailbox.
- **System - Next Boards Session** (plugin): lets you sign in again in place when a session expires.
- **Installer - Next Boards Update Helper** (plugin): lets Joomla download updates for your licence.

## Where to Start

1. [Installation](installation.md)
2. [Quick Start](getting-started.md): your first board in a few minutes
3. [Features](features.md): everything Next Boards does, with a guide for each part

## Support

- Website: https://nextsoftware.dev/
- Email: support@nextsoftware.dev
- License: GNU General Public License version 2 or later
