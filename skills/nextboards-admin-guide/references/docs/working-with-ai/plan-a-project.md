# Plan a project

Start a new project with an AI assistant such as Claude: it creates the board from one of the Next Boards templates, then fills it with cards, checklists and dates from your brief. For a workflow of your own, a skill designs the whole board template for you to import.

> **What you need**
>
> - The assistant connected through the MCP server: see [Get started](getting-started.md).
> - A key with **Boards** and **Cards** at **Read & write** (the quick choice **Everything I may**).
> - Permission to create boards in the workspace you choose.
> - Recommended: the **nextboards-mcp-workflows** and **nextboards-template-builder** [skills](../agent-skills.md).

## What you can ask

```text
Create a Scrum board "Mobile app 2.0" in the Product workspace.
Plan our office move on a new Kanban board: one card per task, due dates up to 30 June.
Break this project brief into cards with checklists, on the Website relaunch board.
Design a board for our hiring process: lists, labels and a "Start date" field.
```

## A new board from a template

The assistant creates boards from the templates Next Boards offers: **Blank board**, **Kanban**, **Scrum**, **Bug tracker**, **Content calendar** and **Personal**. It asks which one fits, unless you said so.

1. **It agrees the board with you:** name, template, workspace and who can see it (private, workspace or public). When you leave the visibility out, the workspace's default is used.
2. **It creates the board.** You are its admin.
3. **It fills it**, if you gave it a brief: one card per task in the right list, with descriptions, due dates and checklists. It shows the cards first and waits for your go-ahead.
4. **It gives you the link.**

Invite the team in Next Boards afterwards: **Share** in the board bar. The assistant cannot add members.

## Your own workflow as a template

The templates have fixed lists. For your own lists, labels and custom fields, use the **nextboards-template-builder** skill:

1. Describe the workflow: "a hiring board with Applied, Screening, Interview, Offer and Hired, a label per team and a Salary range field".
2. The skill writes a board file, checks it with a small script, and gives it to you.
3. In Next Boards, on the boards page, open **More ways to create a board** next to **New board**, choose **Import from JSON…** and pick the file. See [Import & export](../features/import-export.md).

The board then exists, and the assistant can fill it with cards through the MCP server.

## Moving from another tool

To bring boards from Trello, Asana, Jira or a spreadsheet, use the **nextboards-migrate** skill. The steps for each tool are in the import guides: [Trello](../integrations/trello.md), [Asana](../integrations/asana.md), [Jira](../integrations/jira.md), [spreadsheets](../integrations/spreadsheets.md).

## Undo

Undoing a board the assistant created archives it, with its cards. Restore or delete it from **Archived boards**. Each card it added can be undone on its own on the **Changes** tab.

## See also

- [Boards](../features/boards.md)
- [Workspaces](../features/workspaces.md)
- [Meeting notes to cards](notes-to-cards.md)
- [Safety and control](safety-and-control.md)
