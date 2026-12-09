# Your day with AI

Let an AI assistant such as Claude start your day: your stand-up, what is due, what changed on your boards and what is planned in your Planner. Then keep your cards up to date in plain words while you work.

> **What you need**
>
> - The assistant connected through the MCP server: see [Get started](getting-started.md).
> - A key with **My work** and **Boards** at **Read**; add **Cards** at **Read & write** to change cards (the quick choice **Work on cards** does both).
> - The **My Tasks** app for your task list, the **Planner** app for your plan.
> - Recommended: the **nextboards-mcp-workflows** [skill](../agent-skills.md).

## What you can ask

```text
Prepare my stand-up.
What is due for me today and tomorrow?
What changed on the Website board since yesterday?
What is in my Planner this week?
Any notifications I should read?
Mark #42 complete and comment "Sent to the client".
Move the card "Landing page copy" to Review and set the due date to Thursday.
Tick "Proofread" on the checklist of #57.
```

## Your stand-up

Many AI tools show the server's ready-made prompt **Daily stand-up** as a command. Give it a board, or nothing for all your work. The assistant:

1. Checks today's date in **your** time zone.
2. Reads **My Tasks** (the cards assigned to you) and the activity of the last day.
3. Writes three short sections: **Done since yesterday**, **Today**, **Blocked or overdue**, one line per card with its number and board.

"Overdue" and "due today" follow the same rules as the Next Boards screens: a card due on a day is overdue the day after, a card due at a time is overdue from that time.

## Keeping cards up to date

The assistant can change a card the way you would on the board: rename it, change its description, priority, start date or due date, add or remove labels and people, move it to another list or board, mark it complete, archive it, comment, add a checklist and tick its items.

- Name a card by its number (`#42`) or its title. If several cards have the same title, the assistant asks which one.
- Labels and people must already exist on the board.
- Automations run and watchers are notified exactly as if you had made the change yourself. The activity shows your name followed by **via AI assistant**.

## Your Planner

The assistant can read your Planner for any days you name: the time blocks you planned and the cards in them. It cannot add or move blocks; do that in the [Planner](../features/planner.md).

## See also

- [My Tasks and the calendar feed](../features/my-tasks.md)
- [Inbox triage](inbox-triage.md)
- [Sprints and status reports](sprints-and-reports.md)
- [Safety and control](safety-and-control.md)
