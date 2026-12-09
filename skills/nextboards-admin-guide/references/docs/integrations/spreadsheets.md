# Import tasks from Excel, Google Sheets and other tools into Next Boards

Next Boards on your Joomla site can import cards from any CSV file. Use it to bring in a task list kept in Excel or Google Sheets, or the export of another tool such as Monday.com, ClickUp, GitHub Projects, Notion or Airtable. Name the columns the way Next Boards expects, or let a converter do the mapping.

---

## What comes over

Each row becomes a card on an existing board. These columns are read; only `title` is required:

| Column | Value |
|---|---|
| `title` | The card title |
| `description` | Text, Markdown allowed |
| `stage` | The name of a list. Empty: the first list. |
| `priority` | `low`, `medium`, `high` or `urgent` |
| `start_date` | `YYYY-MM-DD` |
| `due_date` | `YYYY-MM-DD`, or `YYYY-MM-DD HH:MM` (read as UTC) for a due time |
| `completed` | `1`, `true`, `yes` or `x` marks the card done |
| `labels` | Label names separated by `;` |
| `assignees` | Joomla usernames separated by `;` |
| `estimate_hours` | The estimate in hours, when the **Time tracking** app is on |
| `field:<name>` | A value for the board's custom field of that name |

Columns can be in any order, and other columns are ignored. The file may use commas or semicolons between cells.

---

## Before you start

- Create the board, or pick one, and be a **board admin** of it: an admin's import creates the lists and labels it does not have yet.
- Add the people as **members of the board**. Only members are assigned.
- Add any custom field first in **Board settings → Custom fields**.
- The quickest template: **Export CSV** from a board in Next Boards and fill in that file.

---

## Step 1: Prepare the sheet

1. Put the column names in the first row, exactly as in the table above.
2. Write dates as `2026-12-24`. In Excel or Google Sheets, format the date column as text or as `yyyy-mm-dd` so it is not changed.
3. Separate several labels or usernames with `;`.
4. For a dropdown custom field, use the option's label; for a checkbox, `1` or empty.

---

## Step 2: Save it as CSV

- **Excel:** **File → Save As**, then choose **CSV UTF-8 (Comma delimited)**.
- **Google Sheets:** **File → Download → Comma-separated values (.csv)**.
- **LibreOffice Calc:** **File → Save As**, file type **Text CSV**, character set **UTF-8**.

Keep each file under 2 MB and 2,000 rows.

---

## Step 3: Import into Next Boards

1. Open the board, then **Board settings → Import / Export**.
2. Under **Import CSV**, choose the file. A preview shows the first rows.
3. Click **Import**.

A summary tells you how many cards were created and lists each skipped row with its row number and the reason. More in [Import and export](../features/import-export.md).

---

## Exports from Monday.com, ClickUp and GitHub Projects

These tools export CSV with their own column names. The free **nextboards-migrate** skill (see [Agent Skills](../agent-skills.md)) has a ready mapping for each:

| Tool | How to export |
|---|---|
| Monday.com | Board menu → **Export board to Excel**. Delete the title rows above the header and the group rows, then save as CSV. |
| ClickUp | The list or view's **…** menu → **Export view** → CSV. |
| GitHub Projects | A table view → view menu → **Export view data**. |

Give the file to an AI assistant that has the skill and can run scripts, such as Claude, or run the converter yourself with Python 3:

```bash
python scripts/csv_to_nextboards.py export.csv -o cards.csv --preset monday
```

The presets are `monday`, `clickup` and `github` (and `asana`, `jira`). For Notion, Airtable or any other table, run `--show-columns`, then write a mapping file that names the source column for each Next Boards column and pass it with `--map`. The converter also maps priorities, people and "done" statuses, and splits big files into 2,000-row parts. With ChatGPT, Gemini or another assistant, check first that it can read skills and run local scripts. Menu names in these tools change; if a step does not match, look for "Export" in the board or view menu.

---

## Good to know

- **CSV carries cards only.** Comments, checklists, attachments and history do not come over. To create a whole board with checklists and comments, the skill can build a board JSON file instead (see [Trello](trello.md) for that route).
- **New cards go to the bottom** of their list.
- A row with an unknown priority or a date that cannot be read is skipped, not half imported. The summary names the row and the reason.

---

## Troubleshooting

**Every card is in the first list.**
The `stage` names do not match and you are not a board admin, so no list was created. Use the board's list names, or ask an admin to import.

**Rows are skipped because of a date.**
The spreadsheet changed the dates to its own format, such as `12/24/2026`. Format the column as text or `yyyy-mm-dd`, save again and import the skipped rows on their own.

**Accents look wrong.**
The file was not saved as UTF-8. In Excel choose **CSV UTF-8**, not plain **CSV**.

**"Too many rows".**
Split the file into parts of at most 2,000 rows.

---

## See also

- [Import and export](../features/import-export.md)
- [Agent Skills](../agent-skills.md)
- [Custom fields](../features/custom-fields.md)
- [Trello](trello.md)
- [Asana](asana.md)
- [Jira](jira.md)
