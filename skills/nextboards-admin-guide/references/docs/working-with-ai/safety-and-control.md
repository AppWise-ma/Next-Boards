# Safety and control

This page explains how you stay in control when an AI assistant such as Claude works in Next Boards through the MCP server: what it may do, how to check a change before it is saved, how to undo it, and how to stop an assistant at once.

> **In short**
>
> - The assistant acts as you, and can never do more than you may do in Next Boards.
> - Each key opens only the toolsets you choose, at **Read** or **Read & write**.
> - Ask for a dry run to see a change before it is saved.
> - Every change is listed for 30 days with an **Undo** button.
> - The assistant never deletes your cards or boards: it archives them.

## Who is the assistant?

Each **MCP key** belongs to one person, and the assistant acts as that person:

- It sees only the workspaces, boards and cards you can see, and your own Inbox.
- It can only do what you may do. On a board where you are an observer, it cannot change a card. If you lose access to a board, so does the key.
- Automations, notifications, due reminders and webhooks follow exactly as if you had made the change yourself.
- Every change appears in the board's activity under your name, followed by **via AI assistant**, so your team can tell.

## What can a key open?

When you make a key, you choose a level for each **toolset** (a group of tools):

| Level | What the assistant may do |
|---|---|
| **Off** | Nothing in that toolset |
| **Read** | Look things up |
| **Read & write** | Look things up and make changes |

The toolsets are **Account and search**, **Boards**, **Cards**, **My work**, **Time tracking**, **Clients** and **Change history**. Give each key only what it needs: a key for status reports needs **Read** only. Three quick choices set them all at once: **Read only**, **Work on cards** and **Everything I may**. You can change a key's toolsets later with **Edit**; the key itself stays the same.

A tool whose app is switched off in **Configuration → Apps** is hidden from every key. Switch the **MCP Server** app off and every assistant stops at once; keys and history are kept for when you switch it back on.

## How do I check a change before it is saved?

Ask for a **dry run**: "do a dry run first". The assistant then gets the full result of the change, with the same checks and the same refusals, and nothing is saved. No notification, automation or webhook goes out during a dry run.

A well-behaved assistant also shows you its plan and waits for your go-ahead before any change. The ready-made prompts and the Next Boards skills tell it to.

## How do I undo a change?

1. Open **Configuration → MCP Server**, tab **Changes**. It lists what assistants changed with your keys, newest first, for 30 days.
2. Click **Undo** next to the change.

![The Changes tab of the MCP Server page listing card, comment and checklist changes made by an assistant, newest first, each with an Undo button](../images/mcp-changes@2x.png)

You can also ask the assistant: "undo your last change".

What undo does:

| The assistant | Undo |
|---|---|
| changed, moved, completed or archived a card | puts the card back as it was |
| created a card or a board | archives it (restore or delete it yourself later) |
| added a comment, a checklist, a time entry or a follow-up | removes it again |
| ticked a checklist item | unticks it |
| stopped your timer | starts it again |

Undo is refused when someone has changed the same thing since, so a later change is never lost. Undo that change by hand.

## Can the assistant delete things?

No tool deletes your cards, boards, lists, comments or files. The assistant can archive a card or a board, and you can restore it from the archived items. The only things undo removes are the ones the assistant added itself.

## Who sees what?

- Each person sees their own keys and their own changes. A Super User can tick **Show everyone's** on the **Keys** and **Changes** tabs, revoke any key and undo any change.
- Only a fingerprint of each key is stored, never the key itself.
- Your Inbox stays private: an assistant sees it only with your own key.

## Stop an assistant

| To stop | Do this |
|---|---|
| One key for a while | **Edit** the key and switch off **Switched on** |
| One key for good | **Revoke** it |
| Every assistant on the site | Switch off the **MCP Server** app in **Configuration → Apps** |

A key also stops when it expires, and when its owner's Joomla account is blocked.

## Limits a Super User can set

On the **Settings** tab of the MCP Server page: requests and changes per minute for each key, a lock-out after repeated wrong keys, and a list of allowed addresses. See [MCP Server](../configuration/mcp-server.md#for-super-users).

## See also

- [Get started with AI](getting-started.md)
- [MCP Server](../configuration/mcp-server.md)
- [Access & permissions](../configuration/access-and-permissions.md)
- [AI features](../ai.md)
