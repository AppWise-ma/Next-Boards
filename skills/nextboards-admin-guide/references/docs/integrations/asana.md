# Move from Asana to Next Boards

You can move the tasks of an Asana project into Next Boards on your Joomla site. Asana exports the project as a CSV file, a converter maps its columns to the Next Boards card columns, and you import the cards into a board.

---

## What comes over

The converter's Asana preset reads these Asana columns:

| Asana column | Becomes in Next Boards |
|---|---|
| `Name` | The card title |
| `Notes` | The description |
| `Section/Column` | The list (stage) |
| `Start Date`, `Due Date` | The start and due dates (as days) |
| `Completed At` | The card is completed |
| `Tags` | Labels |
| `Assignee Email` | The assignee, mapped to a Joomla username |

Other columns, such as a priority or another custom field, can come over too: the converter takes a small mapping file for them (see step 2).

---

## Before you start

- Create the board the cards go to, or pick an existing one. Starting from the **Kanban** template or a blank board is fine: the import can create lists for you.
- Be a **board admin** of that board, so the import can create the lists and labels it needs. For anyone else, cards whose list does not exist go to the first list.
- The assignees need Joomla accounts and must be **members of the board**. Note each person's e-mail address and Joomla username.
- To convert the file you need either an AI assistant with the free **nextboards-migrate** skill (see [Agent Skills](../agent-skills.md)), or Python 3 to run the converter yourself.

---

## Step 1: Export the project from Asana

1. Open the project in Asana.
2. Click the arrow next to the project name and choose **Export/Print → CSV** (in some versions **Export → CSV**).
3. Save the file.

Menu names in Asana change from time to time. If the step does not match, look for "Export" in the project's menu.

---

## Step 2: Convert it to a Next Boards CSV

**With an AI assistant.** Install the **nextboards-migrate** skill in an assistant that can run scripts, such as Claude, and ask "Import this Asana CSV into the Website board". It asks for the usernames, converts the file and tells you what will not come over. With ChatGPT, Gemini or another tool, check first that it can read skills and run local Python scripts.

**By hand.** Download the skill folder from [GitHub](https://github.com/AppWise-ma/Next-Boards) and run:

```bash
python scripts/csv_to_nextboards.py asana.csv -o cards.csv --preset asana
```

To turn e-mail addresses into Joomla usernames, or to add more columns, write a mapping file and pass it with `--map mapping.json`. It overrides the preset key by key:

```json
{
  "user_values": {"jane@example.com": "jane"},
  "priority": "Priority",
  "priority_values": {"High": "high", "Medium": "medium", "Low": "low"}
}
```

Run `--show-columns` to list the columns your file has. Big projects are split into files of at most 2,000 rows (`cards.csv`, `cards-2.csv`, ...).

---

## Step 3: Import the cards into Next Boards

1. Open the board, then **Board settings → Import / Export**.
2. Under **Import CSV**, choose the converted file. A preview shows the first rows.
3. Click **Import**.

A summary tells you how many cards were created and lists each skipped row with the reason. Import each split file the same way. The columns are described in [Import and export](../features/import-export.md).

---

## Good to know

- **Sub-tasks** are their own rows in Asana's export, so they become separate cards.
- **Not carried over:** comments, attachments, task dependencies, project rules and the activity history. A CSV import never carries them.
- **Dates come over as days.** A due time set in Asana is not kept.
- **Custom fields:** create the field on the board first (**Board settings → Custom fields**), then map the Asana column to it with `fields` in the mapping file. It becomes a `field:<name>` column.
- **Limits:** 2 MB and 2,000 rows per file.

---

## Troubleshooting

**All cards landed in the first list.**
The person importing is not a board admin, so the lists from `Section/Column` were not created. Ask a board admin to import, or create the lists first with the same names.

**Cards have no assignees.**
The usernames did not match, or the people are not members of the board. Add them with **Share** in the board menu, check `user_values`, then import again.

**Rows were skipped.**
Read the reasons in the summary. A row without a title or with a date that cannot be read is skipped. Fix those rows and import them again on their own.

**Accents or other letters look wrong.**
Save the file as UTF-8 before converting. Asana's own export already is.

---

## See also

- [Import and export](../features/import-export.md)
- [Agent Skills](../agent-skills.md)
- [Trello](trello.md)
- [Jira](jira.md)
- [Spreadsheets and other tools](spreadsheets.md)
