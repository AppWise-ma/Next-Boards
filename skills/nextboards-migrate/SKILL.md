---
name: nextboards-migrate
description: Move boards and tasks from Trello, Asana, Jira, Monday.com, GitHub Projects, ClickUp or any spreadsheet into Next Boards (the Joomla Kanban board). Converts their exports into a Next Boards board JSON file (a whole new board) or a cards CSV (into an existing board), validates it, and explains the import. Use when the user wants to migrate, switch, import or copy work from another task tool into Next Boards or Joomla.
---

# Migrating to Next Boards

Next Boards imports two formats:

| | Board JSON | Cards CSV |
|---|---|---|
| Creates | a **new board** with lists, labels, custom fields, cards, checklists and comments | **cards on an existing board** (lists and labels are created as needed by a board admin) |
| Import | Boards page → **More ways to create a board** → **Import from JSON…** | Board → **Board settings → Import / Export → Import CSV** |
| Limits | 5 MB, 5,000 cards, 200 lists, 200 labels | 2 MB, 2,000 rows per file |
| Best for | Trello (rich JSON export), or rebuilding a whole board | Asana, Jira, Monday.com, GitHub Projects, ClickUp, spreadsheets |

Formats in detail: [references/board-json.md](references/board-json.md) and [references/cards-csv.md](references/cards-csv.md).

Neither format carries **attachments, automations, card covers made of images or the activity history**. Tell the user up front; files are added again by hand.

## Steps

1. **Ask what they are moving** and get the export file. How to export from each tool: [references/sources.md](references/sources.md).
2. **Pick the route.**
   - Trello JSON export → `scripts/trello_to_nextboards.py` → board JSON.
   - A CSV from Asana, Jira, Monday.com, GitHub Projects or ClickUp → `scripts/csv_to_nextboards.py --preset <tool>` → cards CSV.
   - Any other CSV or spreadsheet → `python scripts/csv_to_nextboards.py file.csv --show-columns`, write a mapping JSON (see the script's help), then convert.
   - Pasted text, a document or a tool without an export → build the board JSON yourself following [references/board-json.md](references/board-json.md).
3. **Map people.** Next Boards matches assignees by **Joomla username**. Ask the user for the usernames (or e-mail → username pairs) and pass them: `--users users.json` for Trello, `user_values` in the CSV mapping. Unmatched people are simply not assigned. With the JSON import, ticking **Add the people assigned in the file as members** makes matched people board members.
4. **Validate.** For board JSON run `python scripts/validate_board_json.py board.json` and fix every ERROR. Read the WARNINGS to the user when they mean lost data.
5. **Hand over** the file(s) with the import steps above and what will not come over. For CSV, the target board must exist; the user (as a board admin) creates it first, ideally from a template with the right lists, or lets the import create lists from the `stage` column.
6. **After the import**, if the Next Boards MCP tools are available, check the result with `boards_list` and `board_get` and compare the counts with the source.

## Mapping guidance

- **Lists.** Trello lists, Asana sections, Jira statuses, Monday groups or statuses and GitHub Project statuses all become Next Boards lists (`stage`). Keep the original order. Done-like statuses can stay as a last list, and cards in them are also marked completed.
- **Priority.** Only `low`, `medium`, `high` and `urgent` exist. Map anything else (P0–P4, Highest…Lowest, Critical, Normal) to the nearest one, and say how you mapped it.
- **Labels.** Tags, labels, issue types, components, epics: pick what helps the team filter. At most 200 labels per board.
- **Custom fields.** Story points, estimates, budgets, URLs or "Client" become custom fields (text, number, date, checkbox, dropdown) in the board JSON. For CSV, the board must already have a field of that name; the column is `field:<name>`.
- **Sub-tasks** become checklist items on the parent card (board JSON), or their own cards with the parent's title in the description (CSV).
- **Comments** come over in board JSON only. They are recorded as the importing user's, so keep the original author and date in the text, as the Trello converter does.
- **Archived or closed items.** Leave them out unless the user wants history (the Trello converter's `--include-archived` brings archived cards in as completed).
- **Very large projects.** Split by project, team or year into several boards (5,000 cards per board JSON, 2,000 rows per CSV file; the CSV converter splits files automatically).

## Scripts

All three use the Python standard library only (Python 3.9+).

| Script | What it does |
|---|---|
| `scripts/trello_to_nextboards.py trello.json -o board.json [--users users.json] [--include-archived] [--title T]` | Trello board export → Next Boards board JSON |
| `scripts/csv_to_nextboards.py export.csv -o cards.csv --preset asana\|jira\|monday\|github\|clickup` (or `--map mapping.json`, `--show-columns`, `--day-first`) | Any CSV → Next Boards cards CSV, split into 2,000-row files |
| `scripts/validate_board_json.py board.json` | Checks a board JSON against the importer's rules |
