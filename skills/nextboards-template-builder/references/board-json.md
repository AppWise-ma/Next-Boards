# Next Boards board JSON (format `nextboards`, version 1)

The file Next Boards writes with **Export JSON** and reads with **Import from JSON…**. Board templates use the same format. The JSON Schema is [board-snapshot.schema.json](board-snapshot.schema.json).

Objects point at each other with **`ref`** strings (`"s1"`, `"l2"`, `"f1"`, `"c7"`). They only need to be unique inside the file; Next Boards makes new ids on import. Unknown keys are ignored, and values the importer cannot read are dropped (not fatal): run `scripts/validate_board_json.py` to see what would be lost.

## Skeleton

```json
{
  "format": "nextboards",
  "version": 1,
  "board": {
    "title": "Website relaunch",
    "description": "Q1 project with the agency.",
    "background": "#0079bf",
    "background_type": "color",
    "params": { "default_view": "kanban" }
  },
  "labels": [
    { "ref": "l1", "title": "Bug", "color": "#d32f2f" }
  ],
  "fields": [
    { "ref": "f1", "name": "Story points", "type": "number", "options": null, "show_on_front": true },
    { "ref": "f2", "name": "Area", "type": "dropdown", "show_on_front": false,
      "options": [ { "id": "o1", "label": "Design", "color": "#7b1fa2" }, { "id": "o2", "label": "Code", "color": "#1565c0" } ] }
  ],
  "stages": [
    { "ref": "s1", "title": "To Do", "color": null, "wip_limit": null, "ordering": 0 },
    { "ref": "s2", "title": "In Progress", "color": null, "wip_limit": 3, "ordering": 1 },
    { "ref": "s3", "title": "Done", "color": null, "wip_limit": null, "ordering": 2 }
  ],
  "cards": [
    {
      "ref": "c1",
      "stage_ref": "s1",
      "title": "Fix the menu on mobile",
      "description": "It closes when you scroll. **Done when** it stays open on iOS and Android.",
      "priority": "high",
      "start_date": "2026-12-01",
      "due_date": "2026-12-24",
      "due_has_time": 0,
      "completed": 0,
      "cover_color": null,
      "is_template": 0,
      "label_refs": ["l1"],
      "fields": { "f1": "3", "f2": "o2" },
      "assignees": ["jane"],
      "checklists": [
        { "title": "Steps", "items": [ { "title": "Reproduce", "completed": 1 }, { "title": "Fix", "completed": 0, "due_date": "2026-12-20" } ] }
      ],
      "comments": [ { "body": "**Jane** (2026-11-01): seen on iPhone 15 too." } ]
    }
  ]
}
```

## Fields

**board**
- `title` (at most 191 characters; the import form can change it), `description` (HTML or text; unsafe HTML is removed).
- `background`: a `#rrggbb` colour, or with `background_type: "gradient"` one of `ocean`, `sunset`, `forest`, `grape`, `peach`, `midnight`, `aurora`, `citrus`. Anything else gives a plain board. An image background cannot travel in a file.
- `params`: `default_view` (`kanban`, `list`, `calendar`, `roadmap`), `notify_members`, `card_aging`, `card_aging_days`, `show_card_numbers`, `due_reminder_default` (minutes before the due time).
- The **workspace and visibility are never read from the file**: the user picks them in the import form.

**labels**: `ref`, `title`, `color` (`#rrggbb`, default `#cccccc`). At most 200.

**fields** (custom fields): `ref`, `name`, `type` = `text` | `number` | `date` | `checkbox` | `dropdown`, `options` for dropdowns (`[{id, label, color}]`, the id is any string unique in the field), `show_on_front` (show as a badge on the card face).

**stages** (the lists, left to right): `ref`, `title`, `color`, `wip_limit` (null or 0 = none), `ordering`. At most 200.

**cards** (at most 5,000):
- `stage_ref` (required; a card whose list is not in the file is skipped), `title` (at most 512), `description` (Markdown).
- `priority`: `low`, `medium`, `high`, `urgent`, or null.
- `start_date`: `YYYY-MM-DD`.
- `due_date` + `due_has_time`: a whole day is `"2026-12-24"` with `due_has_time: 0`. A timed due is a **UTC** date-time `"2026-12-24 14:30:00"` (or ISO 8601 with an offset, converted to UTC) with `due_has_time: 1`.
- `completed`: 1 = done. `is_template`: 1 = a card template (not a work item).
- `label_refs`: label refs. `fields`: `{field ref: value}`, where a number is a decimal string, a date is `YYYY-MM-DD`, a checkbox is `"1"`, a dropdown is the **option id**, and text is as is.
- `assignees`: Joomla **usernames**. Only people who exist on the site are assigned; with "Add the people assigned in the file as members" ticked, they also become board members.
- `checklists`: `[{title, items: [{title, completed, due_date}]}]`, where an item's `due_date` is `YYYY-MM-DD`.
- `comments`: `[{body, username, created}]`. Imported comments are recorded as the importing user's, so put the original author and date in the body.
- `estimate_minutes` (with the Time tracking app), `cover_color` (`#rrggbb`).
- `attachments` are ignored on import.

## Limits

5 MB per file, 5,000 cards, 200 lists, 200 labels.
