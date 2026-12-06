# Next Boards workflows over MCP

Each recipe lists the calls in order, then the shape of the answer. Adapt to what the user asked; skip steps that do not apply.

## Daily stand-up

1. `whoami` for today's date and the time zone.
2. `my_tasks` (tab `assigned`, `include_completed: true`).
3. `activity_list` with `mine: true` and `since_days: 1` (on Monday use `3`).

Answer in three short sections, one line per card (`#12 Fix login redirect (Website › In progress)`):

- **Done since last stand-up**: cards completed or moved to a done list in that window.
- **Today**: open cards due today or in progress.
- **Blocked or overdue**: open cards past their due date, and cards whose description or last comment says they wait on something.

## Weekly status report for a board

1. `boards_list` with `search`, or `search`, to get the board id.
2. `board_get` (with `include_completed: true`).
3. `activity_list` with `board_id` and `since_days: 7`.
4. Optionally `report_overview` with `board_id` and `days: 7` for the numbers.

Report:

1. A two-sentence summary: overall state and the most important change.
2. **Completed this week**: from `card.completed` activity, and cards moved into the last list.
3. **In progress**: per list, the cards in the active lists.
4. **At risk**: overdue cards, cards due within 3 days that have not started, lists over their WIP limit.
5. **Next week**: what is due next week.

Plain and factual; cite cards by number. No cheerleading.

## Inbox triage

1. `inbox_list` (with `with_descriptions: true`).
2. `boards_list` and, for the likely targets, `board_get` to learn their lists.
3. For each Inbox card propose: the board and the list, a due date only if the text implies one, an assignee only if obvious, or **archive** when it is done or noise.
4. Check the moves with `dry_run: true` on `card_move_to_board` (it changes nothing). Show the proposal as a table (card · board › list · due · note) and **wait for confirmation**.
5. Apply: `card_move_to_board` (with `list_id`), then `card_update` for dates and people, or `card_archive`. Keep each `change_id`.
6. Report what moved where, and that it can be undone.

## Sprint planning

1. `board_get` with `with_descriptions: true`.
2. Read the capacity the user gave (cards, points from a custom field, or hours from estimates).
3. Rank the backlog: `urgent` and `high` priority first, then the nearest due date, then cards that unblock others.
4. Propose the sprint: the cards, the total against the capacity, and flags (no assignee, no description, too big: suggest splitting).
5. After confirmation, move the chosen cards with `card_move` to the sprint list (`position: "bottom"`, in the ranked order). For a long list, run the first move with `dry_run: true` to check the list id.

## Meeting notes, e-mail or a document → cards

1. `board_get` to learn the lists, labels and members.
2. Extract the action items. For each: a short action title, a description with the context and the source sentence, the owner (only a board member, matched by name), a due date only when the text gives one ("by Friday" → the date, from `whoami`'s today).
3. Show the list and wait for confirmation. `card_create` with `dry_run: true` checks a card without making it.
4. `card_create` each one in the first list (or the list the user named). Add a checklist with `checklist_add` when an item has sub-steps.
5. Report the new cards with their numbers.

## Overdue sweep

1. `whoami`, then `my_tasks` (or `board_get` for a whole board).
2. List the open cards whose due date is before today.
3. For each, propose: a new date, a new owner, "done already" (`card_complete`), or "no longer needed" (`card_archive`).
4. After confirmation, apply with `card_update` / `card_complete` / `card_archive`, passing the etag from `card_get` as `if_match` when you read the card earlier.

## Time sheet (Time tracking app)

1. `whoami` for the week's dates.
2. `time_report` with `from` / `to` and `group: "day"` (or `board`, `client`, `card`; `group2` for a second level).
3. Summarise hours per day and per board or client, billable against total. Amounts appear only if the user may see rates.

To log time from a description ("2 hours on the homepage card yesterday afternoon"): `search` the card, then `time_log` with `minutes`, `date` and `start`.

## Client follow-up (Clients app)

1. `clients_list` with `search`, then `client_get`.
2. Summarise the client's open follow-ups, boards and recent notes.
3. To add a reminder: `followup_add` with a title and a due date.

## Undo a change

1. `changes_list` (newest first; `limit`, and `before_id` for the next page). Each row has its `change_id`, the tool, a summary, the board and when it was made.
2. Confirm with the user which change to undo when it is not obvious. `change_undo` with `dry_run: true` shows what it would put back.
3. `change_undo` with the `change_id`. A created card or board is archived, not deleted.
4. If it is refused with `CONFLICT`, the same thing was changed again since: tell the user, and fix it by hand with the normal tools.

Changes are kept for 30 days. `change_undo` needs the Change history toolset at Read & write; the user can also click **Undo** on the **Changes** tab of the MCP Server page.
