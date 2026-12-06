# Exporting from other tools

Menu names change from time to time; if a step does not match, look for "Export" in the board, project or view menu.

## Trello

Open the board → **Menu (…) → Print, export and share → Export as JSON**. Save the page that opens as a `.json` file. This works on every Trello plan and contains lists, cards, labels, checklists, members, custom fields and comments (recent actions only on very old boards).

Convert: `python scripts/trello_to_nextboards.py board.json -o nextboards.json --users users.json`

Trello's CSV export (paid plans) also works with `csv_to_nextboards.py` and a mapping (`Card Name`, `List Name`, `Labels`, `Members`, `Due Date`, `Card Description`), but the JSON route keeps more.

## Asana

Open the project → the project name's dropdown → **Export/Print → CSV**. Columns used by the `asana` preset: `Name`, `Notes`, `Section/Column`, `Assignee Email`, `Start Date`, `Due Date`, `Completed At`, `Tags`.

Sub-tasks are exported as rows of their own; they become separate cards. Mention that in the hand-over.

## Jira

**Filters → Advanced issue search**, run a JQL query such as `project = WEB ORDER BY Rank`, then **Export → Export CSV (all fields)**. Columns used by the `jira` preset: `Summary`, `Description`, `Status`, `Priority`, `Due date`, `Resolution`, `Labels`, `Issue Type`, `Component/s`, `Assignee`, `Custom field (Story Points)`.

Jira writes repeated columns (several `Labels`); the converter joins them. Assignees are display names: map them to Joomla usernames with `user_values`. Jira dates such as `24/Dec/26 3:30 PM` are read automatically.

## Monday.com

Open the board → **… (board menu) → More actions → Export board to Excel**. Open the file, **delete the title rows above the column header** and the group header rows between groups, then save as CSV (UTF-8). Columns used by the `monday` preset: `Name`, `Status`, `Group`, `Priority`, `Owner` / `Person`, `Due date` / `Date` / `Timeline`, `Tags`, `Notes` / `Text`.

## GitHub Projects

Open the project in a **table** view → **… (view menu) → Export view data**. Columns used by the `github` preset: `Title`, `Body`, `Status`, `Priority`, `Labels`, `Milestone`, `Assignees`, `Start date`, `Target date`. Assignees are GitHub logins: map them with `user_values`.

## ClickUp

Open the list or view → **… → Export view → CSV** (or **Settings → Import/Export → Export** for a whole workspace). Columns used by the `clickup` preset: `Task Name`, `Task Content`, `Status`, `Priority`, `Start Date`, `Due Date`, `Tags`, `List Name`, `Assignees`.

## Notion, Airtable, Excel, Google Sheets

Export or save the table as CSV, run `python scripts/csv_to_nextboards.py file.csv --show-columns`, and write a mapping file:

```json
{
  "title": "Task",
  "stage": "Status",
  "due_date": "Deadline",
  "assignees": "Owner",
  "labels": ["Tags"],
  "user_values": {"Jane Doe": "jane"},
  "priority_values": {"Must": "high", "Should": "medium", "Could": "low"},
  "split": {"labels": ",", "assignees": ","}
}
```

Then: `python scripts/csv_to_nextboards.py file.csv -o cards.csv --map mapping.json`.

## Another Next Boards site

No conversion needed: on the old site **Board settings → Import / Export → Export JSON**, on the new one **Import from JSON…**.
