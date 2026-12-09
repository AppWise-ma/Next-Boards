# Move from Trello to Next Boards

You can bring a Trello board into Next Boards on your Joomla site with its lists, cards, labels, checklists and comments. Trello exports the board as a JSON file, a small converter turns it into a Next Boards board file, and Next Boards imports it as a new board.

---

## What comes over

The converter reads Trello's JSON export and keeps:

- **Lists**, the open ones, in the same order.
- **Cards**, the open ones, with their descriptions, start and due dates. A due date Trello marked complete makes the card completed.
- **Labels** with colours close to Trello's.
- **Checklists**, with ticked items and item due dates.
- **Comments**, with the original author and date written in the text.
- **Custom fields** of type text, number, date, checkbox and dropdown.
- **Members** as assignees, matched to Joomla usernames.
- The board's background colour, if it is a plain colour.

---

## Before you start

- You need the **Board creator** permission (or any permission to create boards) on the Joomla site. See [Access and permissions](../configuration/access-and-permissions.md).
- The people on the board need Joomla accounts. Note each person's Trello username and their Joomla username.
- To convert the file you need either an AI assistant with the free **nextboards-migrate** skill (see [Agent Skills](../agent-skills.md)), or Python 3 on your computer to run the converter yourself.

---

## Step 1: Export the board from Trello

1. Open the board in Trello.
2. Open the board menu (**…**) and choose **Print, export, and share → Export as JSON**.
3. Save the page that opens as a `.json` file.

JSON export works on every Trello plan.

---

## Step 2: Convert it to a Next Boards file

**With an AI assistant.** Install the **nextboards-migrate** skill in an assistant that can run scripts, such as Claude, and give it the Trello file with a request like "Move my Trello board to Next Boards". It asks for the usernames, runs the converter and the checker, and hands you the file with a list of anything that will not come over. With ChatGPT, Gemini or another tool, check first that it can read skills and run local Python scripts.

**By hand.** Download the skill folder from [GitHub](https://github.com/AppWise-ma/Next-Boards) and run:

```bash
python scripts/trello_to_nextboards.py board.json -o nextboards.json --users users.json
python scripts/validate_board_json.py nextboards.json
```

`users.json` maps Trello usernames to Joomla usernames, for example `{"janedoe12": "jane"}`. Without a mapping, a member keeps their Trello username and is assigned only if a Joomla user has that name. Add `--include-archived` to bring archived cards in as completed, and `--title "New name"` to rename the board. Fix every ERROR the checker reports.

---

## Step 3: Import the board into Next Boards

1. On the boards page, open **More ways to create a board** next to **New board** and choose **Import from JSON…**.
2. Choose the converted file. Keep the title or change it.
3. Pick the workspace and the visibility of the new board.
4. Tick **Add the people assigned in the file as members (matched by username)** so the assignees can open the board.
5. Click **Import**.

You become the owner of the new board. The details of the import are in [Import and export](../features/import-export.md).

---

## Step 4: Check the result

Open the board and compare a few lists and cards with Trello. If your site has the [MCP Server](../configuration/mcp-server.md) switched on and your assistant is connected to it, the skill can compare the card counts for you.

---

## Good to know

- **Not carried over:** attachments, Power-Ups, Butler automations, image covers, votes, stickers and image backgrounds. Add files again by hand, and rebuild automations with [Automation](../features/automation.md).
- **Old comments may be missing.** Trello's board JSON holds only the 1,000 most recent actions, comments included. A workspace export (Trello Premium) has them all.
- **Comments are recorded as yours**, with the original author and date kept in the text.
- **Limits:** 5 MB per file, 5,000 cards, 200 lists and 200 labels. Split a bigger board into several.
- Trello's CSV export (paid plans) also works with the skill's CSV converter, but it carries less than JSON.

---

## Troubleshooting

**The import says "Not a NextBoards board export".**
You imported Trello's own JSON. Convert it first (step 2); Next Boards only reads its own format.

**Cards have no assignees.**
The usernames did not match any Joomla account. Fix `users.json` and convert again, or assign people on the board.

**People cannot open the imported board.**
Tick **Add the people assigned in the file as members** when importing, or add them later with **Share** in the board menu.

**The import says the file is larger than 5 MB or has too many cards.**
Convert without `--include-archived`, or split the work over several boards.

---

## See also

- [Import and export](../features/import-export.md)
- [Agent Skills](../agent-skills.md)
- [Asana](asana.md)
- [Jira](jira.md)
- [Spreadsheets and other tools](spreadsheets.md)
