---
name: nextboards-template-builder
description: Design a Next Boards board (the Joomla Kanban board) from a description of a team's workflow and produce a board JSON file ready to import - lists with WIP limits, labels, custom fields, card templates, checklists and example cards. Use when the user wants a board template, a workflow set up as a Kanban board, or "a board for <process>" in Next Boards.
---

# Building Next Boards board templates

You produce a **board JSON file** (format `nextboards`, version 1) that the user imports with **Boards → More ways to create a board → Import from JSON…**. The format is in [references/board-json.md](references/board-json.md). Ready examples are in `examples/`: `kanban`, `scrum`, `bug-tracker`, `content-calendar`, `personal`.

## Steps

1. **Understand the workflow.** Ask only what you cannot infer: who uses the board, the steps work goes through, what they need to filter or report on, and whether there are recurring tasks. One round of questions at most; otherwise make sensible choices and say what you chose.
2. **Design**, following the guidance below, and show a short outline (lists, labels, fields, sample cards) before writing the file when the design is not obvious.
3. **Write the JSON** with refs (`s1`, `l1`, `f1`, `c1`). Start from the closest example in `examples/`.
4. **Validate** with `python scripts/validate_board_json.py board.json` and fix every error.
5. **Hand over** the file, the import steps, and a short note on how to use the board (what each list means, what the labels are for, which card is a template).

If the Next Boards MCP tools are available and the user prefers the board made directly, use `board_create` with the closest shipped template and then `card_create` for sample cards (the MCP key needs the Boards and Cards toolsets at Read & write; a missing tool means it does not). Lists, labels and fields cannot be created over MCP, so a custom structure still goes through the JSON import.

## Design guidance

**Lists** are the steps of the workflow, left to right.
- 3 to 7 lists. Start with an intake list (`Backlog`, `Ideas`, `Requests`) and end with `Done` (or `Published`, `Shipped`, `Won`).
- One list per step that a *different person* handles or that *waits* on something (`Waiting for client`, `In review`). Do not make a list per person: use assignees.
- Put a **WIP limit** on the busy middle lists (`In progress`: 3 to 5 per person) to show bottlenecks.

**Labels** are for filtering, at most about 8: types (`Bug`, `Feature`, `Chore`), areas (`Design`, `Backend`) or urgency signals that priority does not already cover. Do not duplicate priority (cards have `low` to `urgent`) or status (that is the list). Pick distinct colours: red `#d32f2f`, orange `#ef6c00`, amber `#f9a825`, green `#2e7d32`, teal `#00897b`, blue `#1565c0`, indigo `#3949ab`, purple `#6a1b9a`, pink `#ad1457`, grey `#546e7a`.

**Custom fields** hold what the team must record or report on: `number` (story points, budget, hours), `date` (publish date, renewal), `dropdown` (channel, customer tier, severity: give each option a colour), `checkbox` (approved, invoiced), `text` (URL, reference). Set `show_on_front: true` only for the one or two that matter at a glance. At most about 6.

**Card templates** (`"is_template": 1`) for recurring work: a "New blog post" or "New bug report" card with a description skeleton and a checklist. People create cards from them in one click.

**Sample cards**: 2 to 5 that show how the board is meant to be used. Write them as real examples of the user's work, not "Lorem ipsum". The first card of the first list can be a short "How this board works" card with a checklist of first steps.

**Board settings**: a colour background matching the purpose (`board.background`), `params.default_view` (`calendar` for content calendars and anything date-driven, `roadmap` for plans over months, else `kanban`), `params.card_aging: true` for boards where stale cards matter.

## Ideas by team

| Team | Lists | Labels / fields |
|---|---|---|
| Software sprint | Backlog, Sprint backlog, In progress (WIP 3), In review, Done | Bug, Feature, Chore · Story points (number), Severity (dropdown) |
| Bug tracking | Reported, Triaged, In progress, Fixed, Verified | Severity (dropdown, on front), Browser (text), Customer reported (checkbox) |
| Content calendar | Ideas, Writing, Editing, Scheduled, Published | Blog, Social, Newsletter · Publish date (date, on front), Channel (dropdown); default view calendar |
| Agency client project | Brief, In progress, Internal review, Client review, Approved, Delivered | Design, Dev, Copy · Billable (checkbox), Estimate (number) |
| Sales pipeline | Lead, Contacted, Proposal sent, Negotiation, Won, Lost | Inbound, Referral · Deal value (number, on front), Close date (date) |
| Hiring | Applied, Screening, Interview, Offer, Hired | Role (dropdown), Source (dropdown) · a card template "New candidate" with an interview checklist |
| Support escalations | New, Investigating, Waiting on customer, Resolved | Priority covers urgency · Customer (text), Ticket URL (text) |
| Event planning | To book, Booked, To prepare, Ready, Done | Venue, Catering, Speakers · Budget (number), Deadline via due dates |
| Personal | Today, This week, Later, Done | Home, Work, Errands |

See `examples/client-project.json` for a full example with fields, a card template and checklists.
