# Sprints and status reports

An AI assistant such as Claude can plan the next sprint of a board with you and write the reports nobody likes to write: the weekly status report, a summary of what moved, what is overdue and who has too much on their plate.

> **What you need**
>
> - The assistant connected through the MCP server: see [Get started](getting-started.md).
> - A key with **Boards** at **Read** for reports, and **Cards** at **Read & write** to move cards into a sprint.
> - The **Reports** app for board statistics.
> - Recommended: the **nextboards-mcp-workflows** [skill](../agent-skills.md).

## What you can ask

```text
Write this week's status report for the Website board.
What moved on the Marketing boards in the last 14 days?
Which cards are overdue on the Product Roadmap, and who has them?
Who has the most open cards on the Sprint board?
Plan the next sprint of the Mobile app board: the team can take 12 cards.
What is our completion rate and cycle time this month?
```

## The weekly status report

Many AI tools show the server's ready-made prompt **Weekly status report** as a command. Give it the board. The assistant reads the board and its activity of the last seven days, and writes:

- a two-sentence summary;
- **Completed this week**;
- **In progress**, by list;
- **Overdue and at risk**, with their due dates;
- **Next week**.

Each card is named by its number, so you can open it. Ask for a different shape if your team has one: "as five bullet points", "for the client, without names", "in German".

## Planning a sprint

The ready-made prompt **Plan a sprint** asks for the board and the team's capacity ("10 cards" or "40 hours").

1. **The assistant reads the board** and the cards waiting in the backlog.
2. **It proposes the cards to take**, by priority and due date, within the capacity. It points out cards without a person or without a clear description.
3. **It waits for your go-ahead**, then moves the cards to the sprint's list.

With the **Time tracking** app on, the assistant can also read the time already logged on the cards when you plan in hours: see [Time and clients](time-and-clients.md).

## Board statistics

The assistant can read the same numbers as the [Reports](../features/dashboard-and-reports.md) page, for one board or a workspace, over 7 to 365 days: the number of cards, how many are completed and overdue, the completion rate, the cycle time, and the figures per list and per person. Ask it to explain them or to compare two periods.

## See also

- [Dashboard & reports](../features/dashboard-and-reports.md)
- [Your day with AI](daily-work.md)
- [Time and clients](time-and-clients.md)
- [Safety and control](safety-and-control.md)
