# Meeting notes to cards

Turn meeting notes, an e-mail or a to-do list into Next Boards cards with an AI assistant such as Claude: one card per action point, with the right person, a due date and a checklist where it helps. You check the list before anything is created.

> **What you need**
>
> - The assistant connected through the MCP server: see [Get started](getting-started.md).
> - A key with **Cards** at **Read & write** and **Boards** at **Read** (the quick choice **Work on cards**).
> - To be a member (not an observer) of the board the cards go to.
> - Recommended: the **nextboards-mcp-workflows** [skill](../agent-skills.md).

## What you can ask

```text
Turn these meeting notes into cards on the Website board, in the To do list.
Make a card for each action point in this e-mail. Assign them to the people named.
Add these five tasks to my Inbox, due this Friday.
Create a card "Prepare the launch" with a checklist of the steps in this text.
```

Many AI tools also show the server's ready-made prompt **Meeting notes to cards** as a command. It asks for the board and the notes.

## How the assistant does it

1. **It reads the board.** Its lists, labels and members, so it uses names that exist.
2. **It picks out the action points.** For each one: a short title, a description, the person (only someone who is a member of the board), a due date when the notes give one, and a priority if the notes say it is urgent.
3. **It shows you the list** and waits for your go-ahead. Change anything in plain words: "the second one is for Sam", "no date for the last one".
4. **It creates the cards** at the bottom of the list you chose, adds checklists where you asked for them, and gives you a link to each card.

Automations run on the new cards as if you had made them, and the people assigned are notified as usual.

## Dates and times

Dates are read in **your** time zone, the one in your Joomla profile. "Friday" becomes a due day; "Friday at 3 pm" becomes a due time. Ask "use the 14th of March" when the notes are ambiguous.

## What it cannot do

These stay manual, in Next Boards:

- Add a list, a label, a custom field or a board member. The assistant uses the ones the board already has, and says so when one is missing.
- Assign someone who is not a member of the board.
- Attach files.

## Undo

Every card the assistant creates is listed on the **Changes** tab of **Configuration → MCP Server** for 30 days. Click **Undo**, or ask "undo the cards you just made": undoing a new card archives it.

## See also

- [Cards](../features/cards.md)
- [Inbox](../features/inbox.md)
- [Plan a project](plan-a-project.md)
- [Safety and control](safety-and-control.md)
