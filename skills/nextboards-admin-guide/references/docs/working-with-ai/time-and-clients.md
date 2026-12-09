# Time and clients

For agencies and freelancers: an AI assistant such as Claude can start and stop your timer, log the time you forgot, write your timesheet summary, look up a client and set a follow-up, all in plain words.

> **What you need**
>
> - The assistant connected through the MCP server: see [Get started](getting-started.md).
> - For time: the **Time tracking** app, and a key with **Time tracking** at **Read & write**.
> - For clients: the **Clients** app, a key with **Clients** (at **Read & write** to add follow-ups), and the site permission to view clients (to manage them for follow-ups).
> - Recommended: the **nextboards-mcp-workflows** [skill](../agent-skills.md).

Each app works on its own: you can use the time tools without the Clients app, and the reverse.

## What you can ask

```text
Start a timer on #42.
Stop my timer with the note "first draft done".
Log 90 minutes on the card "Homepage design" for yesterday.
How many hours did I log this week, per board?
Make a timesheet for March, by client and card.
Which clients have open follow-ups?
Show me the Acme page: boards, contacts and follow-ups.
Remind me to call Acme about the quote next Tuesday at 10.
```

## Time tracking

- **Timer.** "Start a timer on #42" starts it; a timer already running for you is stopped first, as in Next Boards. "Stop my timer" stops it, with a note if you give one. "What am I timing?" shows the running timer.
- **Log time afterwards.** Give the card, the minutes and the day (today if you leave it out). The time is recorded in your time zone, starting at 09:00 unless you say otherwise.
- **Reports.** Logged time between two days, grouped by day, week, month, person, board, client or card, and a second level if you like ("by client, then by card"). You see your own time, plus everyone's on boards you administer. Amounts in money are only shown to someone with the permission to manage rates.

The assistant cannot change the rates, set an estimate or lock entries for invoicing; do that in Next Boards. See [Time tracking](../features/time-tracking.md).

## Clients

- **Look up.** The client list (search by name, filter by lead, active or past, or by tag), and a client's page.
- **Follow-ups.** "Remind me to call Acme next Tuesday at 10" adds a follow-up to the client, for you or for a colleague, on a day or at a time, linked to a card if you name one. You get the usual reminder when it is due.

The assistant cannot create or change clients, contacts or client reviews; do that in Next Boards. See [Clients](../features/clients.md).

## Undo

Logged time, a timer you started and a follow-up are listed on the **Changes** tab of **Configuration → MCP Server** for 30 days, each with an **Undo** button.

## See also

- [Time tracking](../features/time-tracking.md)
- [Clients](../features/clients.md)
- [Sprints and status reports](sprints-and-reports.md)
- [Safety and control](safety-and-control.md)
