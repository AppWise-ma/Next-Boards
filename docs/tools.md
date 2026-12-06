# Next Boards MCP tools

The tools the Next Boards MCP server offers in version 6.1.0: 34 tools in 7 toolsets, and 5 prompts. Every tool acts as the owner of the MCP key, with that person's permissions.

## Which tools a key gets

An MCP key sets each toolset to **Off**, **Read** or **Read & write** (Next Boards: **Configuration → MCP Server**, Keys tab). At **Read** the key gets the toolset's read tools; at **Read & write** it gets all of them. A tool the key does not open is not offered at all, and calling it answers "Unknown tool". A tool of an app that is switched off in **Configuration → Apps** is not offered either. The owner's own permissions still apply on top of the key.

| Toolset | Id | What it covers | Read tools | Write tools |
|---|---|---|---|---|
| Account and search | `account` | Who the user is, today's date, search across workspaces, boards and cards. | `whoami`, `search` | - |
| Boards | `boards` | Workspaces and boards: list, read with lists and cards, create from a template, activity, reports. | `activity_list`, `report_overview`, `workspaces_list`, `boards_list`, `board_get`, `board_templates_list` | `board_create` |
| Cards | `cards` | Read, create, change, move, complete and archive cards; comments and checklists. | `card_get` | `card_create`, `card_update`, `card_move`, `card_move_to_board`, `card_complete`, `card_archive`, `comment_add`, `checklist_add`, `checklist_item_toggle` |
| My work | `work` | My Tasks, the personal Inbox, the Planner and notifications. | `my_tasks`, `inbox_list`, `notifications_list`, `planner_get` | `inbox_add` |
| Time tracking | `time` | The running timer, time entries and the time report (Time tracking app). | `time_running`, `time_report` | `time_start`, `time_stop`, `time_log` |
| Clients | `clients` | Clients and their follow-ups (Clients app). | `clients_list`, `client_get` | `followup_add` |
| Change history | `history` | Undo a change made through these tools. | `changes_list` | `change_undo` |

Dates: a due date is `YYYY-MM-DD` (a whole day) or `YYYY-MM-DD HH:MM` in the user's own time zone (`whoami` gives the zone and today's date).

## Write tools: dry run, etag, undo

- Every write tool takes `dry_run` (boolean). With `true` it changes nothing and answers what would happen.
- The card writes that list `if_match` below accept the etag `card_get` returns. When the card changed since you read it, the write is refused with `CONFLICT`: read it again, then retry.
- On the Next Boards MCP server, every write answers a `change_id` (`chg_` and 24 hex characters). `change_undo` reverts it and `changes_list` lists your recent changes. Changes are kept for 30 days. The **Changes** tab on the MCP Server page shows the same list, with **Undo**. Undo is refused when the same thing was changed again since.
- Nothing is deleted for good. `card_archive` archives a card, and undoing a create archives what was made.
- Every change shows in the board's activity under the key owner's name, followed by "via AI assistant".

## Account and search (toolset `account`)

Who the user is, today's date, search across workspaces, boards and cards.

### `whoami`

The signed-in user, their time zone and today's date there, what this API key may do (its scopes), and which apps are on. Call it first when dates matter.

It answers `user_id`, `name`, `username`, `time_zone`, `today`, `now`, `key` (the key's name), `toolsets` (the key's level per toolset: `read` or `write`), `scopes`, `super_user` and `apps` (the apps that are on).

Key level: **Read**.

No arguments.

### `search`

Search workspaces, boards and cards the user can see by words in their title; "#123" finds card number 123.

Key level: **Read**. Needs the **Quick Search** app.

| Argument | Type | Required | Notes |
|---|---|---|---|
| `query` | string | yes | 1 to 200 characters. |

## Boards (toolset `boards`)

Workspaces and boards: list, read with lists and cards, create from a template, activity, reports.

### `activity_list`

What happened, newest first: on one card, on one board, or (with neither) on the user's boards. since_days limits it to recent days; mine to what the user did.

Key level: **Read**.

| Argument | Type | Required | Notes |
|---|---|---|---|
| `board_id` | integer |  |  |
| `card_id` | integer |  |  |
| `since_days` | integer |  | 1 to 90. |
| `mine` | boolean |  |  |
| `limit` | integer |  | 1 to 200. Default 50. |

### `report_overview`

Totals for the user's visible boards (or one board / workspace) over the last days: cards, completed, overdue, completion rate, cycle time, per list and per person.

Key level: **Read**. Needs the **Reports** app.

| Argument | Type | Required | Notes |
|---|---|---|---|
| `board_id` | integer |  |  |
| `workspace_id` | integer |  |  |
| `days` | integer |  | 7 to 365. Default 30. |

### `workspaces_list`

The workspaces the user belongs to (a workspace groups boards and has its own members).

Key level: **Read**.

No arguments.

### `boards_list`

The boards the user can open, with their workspace. Use search to narrow by title. Archived boards are left out unless archived is true.

Key level: **Read**.

| Argument | Type | Required | Notes |
|---|---|---|---|
| `search` | string |  | At most 100 characters. Part of the board title. |
| `workspace_id` | integer |  | Only boards of this workspace. |
| `starred` | boolean |  | Only boards the user starred. |
| `archived` | boolean |  | List archived boards instead. |
| `limit` | integer |  | 1 to 200. Default 100. |

### `board_get`

A board with its lists (in order) and their cards: id, #number, title, labels, assignees, due date, priority, done state and badge counts. Also its labels and members, which card_create / card_update take by id. Completed cards are included unless include_completed is false.

Key level: **Read**.

| Argument | Type | Required | Notes |
|---|---|---|---|
| `board_id` | integer | yes |  |
| `list_id` | integer |  | Only this list. |
| `include_completed` | boolean |  | Default true. |
| `with_descriptions` | boolean |  | Add each card's description (shortened). Default false. |

### `board_templates_list`

Templates a new board can start from (lists, labels and sample cards). Pass a template key to board_create.

Key level: **Read**.

No arguments.

### `board_create` (write)

Create a board from a template (board_templates_list; "blank" or "kanban" when unsure) in a workspace (0 or none = the Default workspace). Needs the "create boards" permission. Undo archives it.

Key level: **Read & write**. Also takes `dry_run`.

| Argument | Type | Required | Notes |
|---|---|---|---|
| `title` | string | yes | 1 to 255 characters. |
| `template` | string |  | At most 64 characters. Template key, default "kanban". |
| `workspace_id` | integer |  | 0 or more. |
| `visibility` | string |  | One of: `private`, `workspace`, `public`. Default: the workspace's default. |
| `description` | string |  | At most 5000 characters. |

## Cards (toolset `cards`)

Read, create, change, move, complete and archive cards; comments and checklists.

### `card_get`

One card in full: description, labels, assignees, dates, checklists with their items, comments and recent activity. Also its etag: pass it as if_match to a card write to change it only if nobody else did.

Key level: **Read**.

| Argument | Type | Required | Notes |
|---|---|---|---|
| `card_id` | integer | yes |  |

### `card_create` (write)

Add a card at the bottom of a list (list ids come from board_get). Labels and assignees are ids from board_get; assignees must be board members.

Key level: **Read & write**. Also takes `dry_run`.

| Argument | Type | Required | Notes |
|---|---|---|---|
| `board_id` | integer | yes |  |
| `list_id` | integer | yes |  |
| `title` | string | yes | 1 to 255 characters. |
| `description` | string |  | At most 20000 characters. Markdown. |
| `due` | string or null |  | "YYYY-MM-DD" (a whole day) or "YYYY-MM-DD HH:MM" in the user's time zone; "" or null clears it. |
| `start_date` | string |  | Format: `^\d{4}-\d{2}-\d{2}$`. |
| `priority` | string |  | One of: "", `low`, `medium`, `high`, `urgent`. "" = none. |
| `label_ids` | array of integer |  | At most 20 items. |
| `assignee_ids` | array of integer |  | At most 20 items. |

### `card_update` (write)

Change the fields you pass and leave the others as they are. label_ids / assignee_ids replace the whole set.

Key level: **Read & write**. Also takes `dry_run` and `if_match`.

| Argument | Type | Required | Notes |
|---|---|---|---|
| `card_id` | integer | yes |  |
| `title` | string |  | 1 to 255 characters. |
| `description` | string |  | At most 20000 characters. |
| `due` | string or null |  | "YYYY-MM-DD" (a whole day) or "YYYY-MM-DD HH:MM" in the user's time zone; "" or null clears it. |
| `start_date` | string or null |  | "YYYY-MM-DD"; "" or null clears it. |
| `priority` | string |  | One of: "", `low`, `medium`, `high`, `urgent`. "" = none. |
| `label_ids` | array of integer |  | At most 20 items. |
| `assignee_ids` | array of integer |  | At most 20 items. |

### `card_move` (write)

Move a card to another list of the SAME board (or reorder it): at the top, the bottom (default) or right after another card.

Key level: **Read & write**. Also takes `dry_run` and `if_match`.

| Argument | Type | Required | Notes |
|---|---|---|---|
| `card_id` | integer | yes |  |
| `list_id` | integer | yes |  |
| `position` | string |  | One of: `top`, `bottom`. Ignored when after_card_id is given. |
| `after_card_id` | integer |  |  |

### `card_move_to_board` (write)

Move a card to a list of ANOTHER board (also into or out of the user's Inbox, see inbox_list). Labels and custom fields are matched by name; people who are not members of the target board are dropped.

Key level: **Read & write**. Also takes `dry_run` and `if_match`.

| Argument | Type | Required | Notes |
|---|---|---|---|
| `card_id` | integer | yes |  |
| `board_id` | integer | yes |  |
| `list_id` | integer | yes |  |
| `position` | string |  | One of: `top`, `bottom`. |

### `card_complete` (write)

Mark a card complete (or open it again with completed false). Automations for "card completed" run.

Key level: **Read & write**. Also takes `dry_run` and `if_match`.

| Argument | Type | Required | Notes |
|---|---|---|---|
| `card_id` | integer | yes |  |
| `completed` | boolean |  | Default true. |

### `card_archive` (write)

Archive a card: it leaves the board but can be restored (change_undo, or the board's archived items). Nothing is deleted.

Key level: **Read & write**. Also takes `dry_run` and `if_match`.

| Argument | Type | Required | Notes |
|---|---|---|---|
| `card_id` | integer | yes |  |

### `comment_add` (write)

Add a comment to a card (markdown). Watchers and assignees are notified as usual.

Key level: **Read & write**. Needs the **Comments** app. Also takes `dry_run`.

| Argument | Type | Required | Notes |
|---|---|---|---|
| `card_id` | integer | yes |  |
| `text` | string | yes | 1 to 10000 characters. |

### `checklist_add` (write)

Add a checklist to a card, with its items in order.

Key level: **Read & write**. Needs the **Checklists** app. Also takes `dry_run`.

| Argument | Type | Required | Notes |
|---|---|---|---|
| `card_id` | integer | yes |  |
| `title` | string | yes | 1 to 255 characters. |
| `items` | array of string |  | At most 50 items. Each 1 to 500 characters. |

### `checklist_item_toggle` (write)

Tick (or untick with completed false) a checklist item; item ids come from card_get.

Key level: **Read & write**. Needs the **Checklists** app. Also takes `dry_run`.

| Argument | Type | Required | Notes |
|---|---|---|---|
| `item_id` | integer | yes |  |
| `completed` | boolean |  | Default true. |

## My work (toolset `work`)

My Tasks, the personal Inbox, the Planner and notifications.

### `my_tasks`

Cards across all boards that are assigned to the user (default), that they watch, or that they created; open ones unless include_completed. Sorted by due date.

Key level: **Read**. Needs the **My Tasks** app.

| Argument | Type | Required | Notes |
|---|---|---|---|
| `tab` | string |  | One of: `assigned`, `watching`, `created`. |
| `include_completed` | boolean |  |  |
| `workspace_id` | integer |  |  |

### `inbox_list`

The user's personal Inbox: quick notes and e-mailed cards waiting to be sorted onto boards. Gives the Inbox's board_id and list_id (for card_move_to_board) and its cards.

Key level: **Read**. Needs the **Inbox** app.

| Argument | Type | Required | Notes |
|---|---|---|---|
| `with_descriptions` | boolean |  |  |

### `inbox_add` (write)

Capture a card in the user's Inbox, to sort onto a board later.

Key level: **Read & write**. Needs the **Inbox** app. Also takes `dry_run`.

| Argument | Type | Required | Notes |
|---|---|---|---|
| `title` | string | yes | 1 to 255 characters. |
| `description` | string |  | At most 20000 characters. |
| `due` | string |  | At most 16 characters. "YYYY-MM-DD" or "YYYY-MM-DD HH:MM". |

### `notifications_list`

The user's notifications (assignments, mentions, due reminders, comments...), newest first.

Key level: **Read**. Needs the **Notifications** app.

| Argument | Type | Required | Notes |
|---|---|---|---|
| `unread_only` | boolean |  |  |
| `limit` | integer |  | 10 to 100. |

### `planner_get`

The user's planned time blocks between two days (their own calendar of focus time and planned cards).

Key level: **Read**. Needs the **Planner** app.

| Argument | Type | Required | Notes |
|---|---|---|---|
| `from` | string |  | Format: `^\d{4}-\d{2}-\d{2}$`. First day; default today. |
| `to` | string |  | Format: `^\d{4}-\d{2}-\d{2}$`. Last day (included); default from + 6 days. |

## Time tracking (toolset `time`)

The running timer, time entries and the time report (Time tracking app).

### `time_running`

The user's running timer, if any (one per person): card, start time, minutes so far.

Key level: **Read**. Needs the **Time tracking** app.

No arguments.

### `time_start` (write)

Start the user's timer on a card. A timer already running on another card is stopped first.

Key level: **Read & write**. Needs the **Time tracking** app. Also takes `dry_run`.

| Argument | Type | Required | Notes |
|---|---|---|---|
| `card_id` | integer | yes |  |
| `note` | string |  | At most 500 characters. |
| `billable` | boolean |  | Default true. |

### `time_stop` (write)

Stop the user's running timer and keep the time.

Key level: **Read & write**. Needs the **Time tracking** app. Also takes `dry_run`.

| Argument | Type | Required | Notes |
|---|---|---|---|
| `note` | string |  | At most 500 characters. |

### `time_log` (write)

Log time spent on a card after the fact: minutes, the day (default today) and start time (default 09:00) in the user's time zone.

Key level: **Read & write**. Needs the **Time tracking** app. Also takes `dry_run`.

| Argument | Type | Required | Notes |
|---|---|---|---|
| `card_id` | integer | yes |  |
| `minutes` | integer | yes | 1 to 1440. |
| `date` | string |  | Format: `^\d{4}-\d{2}-\d{2}$`. |
| `start` | string |  | Format: `^\d{2}:\d{2}$`. |
| `note` | string |  | At most 500 characters. |
| `billable` | boolean |  |  |

### `time_report`

Logged time between two days, grouped by day, week, month, user, board, client or card. The user sees their own time plus everyone's on boards they administer (all of it with the "view all time" permission); amounts only with the rates permission.

Key level: **Read**. Needs the **Time tracking** app.

| Argument | Type | Required | Notes |
|---|---|---|---|
| `from` | string | yes | Format: `^\d{4}-\d{2}-\d{2}$`. |
| `to` | string | yes | Format: `^\d{4}-\d{2}-\d{2}$`. |
| `group` | string |  | One of: `day`, `week`, `month`, `user`, `board`, `client`, `card`. |
| `group2` | string |  | One of: "", `day`, `week`, `month`, `user`, `board`, `client`, `card`. |
| `board_id` | integer |  |  |
| `user_id` | integer |  |  |

## Clients (toolset `clients`)

Clients and their follow-ups (Clients app).

### `clients_list`

The client directory: search by name, filter by lifecycle (lead, active, past).

Key level: **Read**. Needs the **Clients** app.

| Argument | Type | Required | Notes |
|---|---|---|---|
| `search` | string |  | At most 100 characters. |
| `lifecycle` | string |  | One of: `lead`, `active`, `past`. |
| `tag` | string |  | At most 50 characters. |

### `client_get`

One client: details, contacts, follow-ups, boards, notes; and hours / reviews when those apps are on.

Key level: **Read**. Needs the **Clients** app.

| Argument | Type | Required | Notes |
|---|---|---|---|
| `client_id` | integer | yes |  |

### `followup_add` (write)

Add a follow-up (a dated to-do about a client, e.g. "call back about the quote"). Its owner gets a reminder when it is due.

Key level: **Read & write**. Needs the **Clients** app. Also takes `dry_run`.

| Argument | Type | Required | Notes |
|---|---|---|---|
| `client_id` | integer | yes |  |
| `title` | string | yes | 1 to 255 characters. |
| `due` | string | yes | At most 16 characters. "YYYY-MM-DD" or "YYYY-MM-DD HH:MM" (user's time zone). |
| `assignee_id` | integer |  | Default: the user. |
| `card_id` | integer |  | A card it is about. |

## Change history (toolset `history`)

Undo a change made through these tools.

### `changes_list`

The latest changes made through these tools (newest first), with the change_id change_undo takes. Kept for 30 days.

Key level: **Read**.

| Argument | Type | Required | Notes |
|---|---|---|---|
| `limit` | integer |  | 1 to 100. |
| `before_id` | integer |  | Paging: the smallest id of the previous page. |

### `change_undo` (write)

Revert a change made through these tools, by the change_id its write answered. Only your own changes; refused when the thing changed again since.

Key level: **Read & write**. Also takes `dry_run`.

| Argument | Type | Required | Notes |
|---|---|---|---|
| `change_id` | string | yes | Format: `^chg_[0-9a-f]{24}$`. |

## Prompts

Ready-made prompts; many AI clients show them as commands.

| Prompt | Title | What it does | Arguments |
|---|---|---|---|
| `daily_standup` | Daily stand-up | What I finished yesterday, what I am on today, and what is blocked or overdue. | `board` (optional) |
| `weekly_report` | Weekly status report | A status report of one board for the past week: progress, what moved, risks. | `board` |
| `triage_inbox` | Triage my Inbox | Go through my Inbox and propose where each card belongs. |  |
| `plan_sprint` | Plan a sprint | Pick the cards for the next sprint of a board, given a capacity. | `board`, `capacity` (optional) |
| `notes_to_cards` | Meeting notes to cards | Turn meeting notes into cards with owners and due dates. | `board`, `notes` |

## Resources

| Address | What it is |
|---|---|
| `nextboards://board/{id}` | A board with its lists and open cards, as board_get returns it. |
| `nextboards://card/{id}` | One card in full, as card_get returns it. |
