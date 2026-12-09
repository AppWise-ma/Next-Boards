# Inbox triage

Your Inbox collects quick ideas, e-mails and loose tasks. An AI assistant such as Claude can empty it with you: it proposes a board, a list and a due date for each card, and moves them once you agree. It can also drop new items into your Inbox while you talk.

> **What you need**
>
> - The assistant connected through the MCP server: see [Get started](getting-started.md).
> - A key with **My work**, **Cards** and **Boards** (the quick choice **Work on cards**).
> - The **Inbox** app switched on.
> - Recommended: the **nextboards-mcp-workflows** [skill](../agent-skills.md).

## What you can ask

```text
Triage my Inbox.
Put "Call the printer about the flyers" in my Inbox, due tomorrow.
What is in my Inbox that has a due date?
Move every Inbox card about the website to the Website board, list Backlog.
Archive the Inbox cards that are already done.
```

## How a triage goes

Many AI tools show the server's ready-made prompt **Triage my Inbox** as a command.

1. **The assistant reads your Inbox and your boards.**
2. **It proposes a home for each card** in a table: the board and list it belongs to, a due date when the text implies one, or "archive" when it is done or noise.
3. **It waits for your go-ahead.** Change the table in plain words: "the third goes to Marketing", "keep the last one in the Inbox".
4. **It moves the cards** to their boards and sets the details. A card keeps its description, checklists, comments and files when it moves.

A card can only move to a board where you are a member. Your Inbox is private: nobody else, not even a Super User, sees it, and the assistant sees it only because it acts as you.

## Adding to your Inbox

"Put this in my Inbox" adds a card at the bottom of your Inbox, with a description and a due date if you give them. Use it for anything that has no board yet. E-mails you forward to your Inbox address arrive there too: see [E-mail to Inbox](../configuration/email-to-inbox.md).

## See also

- [Inbox](../features/inbox.md)
- [Your day with AI](daily-work.md)
- [Meeting notes to cards](notes-to-cards.md)
- [Safety and control](safety-and-control.md)
