# Next Boards cards CSV

Cards can be imported into an **existing board** from a CSV file: **Board settings → Import / Export → Import CSV**. The same columns come out of **Export CSV**, so an export is the easiest template.

- The first line names the columns. Only `title` is required. Columns can be in any order; unknown columns are ignored.
- Cells may be separated by commas or semicolons. Use UTF-8.
- At most **2 MB** and **2,000 rows** per file. Empty rows are skipped.
- New cards go to the bottom of their list.
- A row that cannot be read is skipped and listed, with its row number and the reason, in the summary after the import.

| Column | Value |
|---|---|
| `title` | The card title (required, at most 512 characters) |
| `description` | Text; Markdown allowed |
| `stage` | The name of a list (any case). Empty: the first list. A name the board does not have: a board admin's import **creates** that list; anyone else's puts the card in the first list. |
| `priority` | empty, `low`, `medium`, `high` or `urgent` |
| `start_date` | `YYYY-MM-DD` |
| `due_date` | `YYYY-MM-DD` for a whole day; with a time (`YYYY-MM-DD HH:MM`, read as UTC, or ISO 8601 with an offset) it is a timed due date |
| `completed` | `1`, `true`, `yes` or `x` = done |
| `labels` | Label names separated by `;`. A name the board does not have is created by a board admin's import. |
| `assignees` | Joomla usernames separated by `;`. Only board members are assigned. |
| `estimate_hours` | With the Time tracking app on: the card's estimate in hours (`1.5`) |
| `field:<name>` | The value of the board's custom field of that name: number, `YYYY-MM-DD`, checkbox `1`/empty, dropdown by option label |

Exported files also have `number`, `created`, `modified` and `time_hours`; the import ignores them.

A cell that starts with `=`, `+`, `-` or `@` is written with a leading apostrophe in an export, so spreadsheets never run it as a formula. The import removes that apostrophe again for number fields.

## Example

```csv
title,stage,priority,due_date,labels,assignees,description
Write release notes,To Do,high,2026-12-01,Docs;Release,maya,Cover the new MCP server.
Fix login redirect,In Progress,urgent,,Bug,,
Plan Q1 roadmap,Backlog,,2027-01-10,,,
```
