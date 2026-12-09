# Move from Jira to Next Boards

You can move Jira issues into Next Boards on your Joomla site. Jira exports the issues of a search as a CSV file, a converter maps its columns to the Next Boards card columns, and you import the cards into a board. Each Jira status becomes a list.

---

## What comes over

The converter's Jira preset reads these Jira columns:

| Jira column | Becomes in Next Boards |
|---|---|
| `Summary` | The card title |
| `Description` | The description |
| `Status` | The list (stage) |
| `Priority` | The priority: Highest, Blocker and Critical → urgent; High and Major → high; Medium → medium; Low, Minor, Lowest and Trivial → low |
| `Start date`, `Due date` | The start and due dates (as days) |
| `Resolution` | The card is completed when it has one |
| `Labels`, `Issue Type`, `Component/s` | Labels |
| `Assignee` | The assignee, mapped to a Joomla username |
| `Custom field (Story Points)` | The custom field "Story points" |

Jira repeats some columns (several `Labels` columns, for example); the converter joins them. Jira dates such as `24/Dec/26 3:30 PM` are read as they are.

---

## Before you start

- Create the board the cards go to, or pick an existing one. Be a **board admin** of it, so the import can create a list for each status and the labels it needs.
- For story points, add a **Number** custom field named "Story points" in **Board settings → Custom fields** first.
- The assignees need Joomla accounts and must be **members of the board**. Jira exports display names ("Jane Doe"), so note each person's Joomla username.
- To convert the file you need either an AI assistant with the free **nextboards-migrate** skill (see [Agent Skills](../agent-skills.md)), or Python 3 to run the converter yourself.

---

## Step 1: Export the issues from Jira

1. In Jira, open the issue search (**Filters → Advanced issue search**, or **Search work items** in newer menus).
2. Switch to JQL and search for what you want to move, for example `project = WEB ORDER BY Rank`.
3. Choose **Export → Export CSV (all fields)**.
4. Save the file.

A Jira export has a size limit per file (1,000 issues on many Jira Cloud sites). For a bigger project, export in parts, for example one query per year or per component.

---

## Step 2: Convert it to a Next Boards CSV

**With an AI assistant.** Install the **nextboards-migrate** skill in an assistant that can run scripts, such as Claude, and ask "Import this Jira export into the Web project board". It asks how people map to usernames, converts the file and says what will not come over. With ChatGPT, Gemini or another tool, check first that it can read skills and run local Python scripts.

**By hand.** Download the skill folder from [GitHub](https://github.com/AppWise-ma/Next-Boards) and run:

```bash
python scripts/csv_to_nextboards.py jira.csv -o cards.csv --preset jira --map mapping.json
```

The mapping file adds what the preset cannot know, such as the usernames:

```json
{
  "user_values": {"Jane Doe": "jane", "Bob Martin": "bob"}
}
```

Run `--show-columns` to see your file's columns. Files over 2,000 rows are split (`cards.csv`, `cards-2.csv`, ...).

---

## Step 3: Import the cards into Next Boards

1. Open the board, then **Board settings → Import / Export**.
2. Under **Import CSV**, choose the converted file and check the preview.
3. Click **Import**.

A summary lists how many cards were created and each skipped row with its reason. The columns are described in [Import and export](../features/import-export.md).

After the import, reorder the lists in **Board settings → Stages** if the order of the statuses differs from your Jira board.

---

## Good to know

- **Sub-tasks** are their own rows in the export, so they become separate cards.
- **Not carried over:** comments, attachments, issue links, sprints, worklogs, workflows and the history. A CSV import never carries them. Use [Time tracking](../features/time-tracking.md) for new time.
- **Descriptions** come over as plain text. Jira formatting may show as raw markup; tidy the important cards by hand.
- **Dates come over as days.** A time of day is not kept.
- **Limits:** 2 MB and 2,000 rows per file.

---

## Troubleshooting

**Every status became a list, including old ones.**
That is how statuses map. Move the cards and delete the extra lists, or narrow the JQL before exporting.

**Done issues are still open.**
Cards are completed only when the `Resolution` column has a value. If your Jira workflow does not set a resolution, add `"done_values": ["Done"]` and `"completed": "Status"` to the mapping file and convert again.

**Cards have no assignees.**
The display names were not in `user_values`, or the people are not board members. Add them with **Share** in the board menu and import again.

**Story points are missing.**
The board has no custom field named "Story points", or your Jira calls the column something else. Check with `--show-columns` and set `fields` in the mapping.

---

## See also

- [Import and export](../features/import-export.md)
- [Agent Skills](../agent-skills.md)
- [Custom fields](../features/custom-fields.md)
- [Trello](trello.md)
- [Asana](asana.md)
- [Spreadsheets and other tools](spreadsheets.md)
