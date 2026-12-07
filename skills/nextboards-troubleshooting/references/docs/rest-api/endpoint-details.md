# Endpoint details

## Endpoints

All paths below are relative to `https://www.example.com/api/index.php/v1/nextboards`. Each needs
the **REST API** app, plus the app named in the table, and a key holding the permission.

| Purpose | Method and path | Permission | App |
|---|---|---|---|
| Who the key acts as | `GET /me` | any | |
| List workspaces | `GET /workspaces` | `boards:read` | |
| One workspace | `GET /workspaces/{id}` | `boards:read` | |
| List boards | `GET /boards` | `boards:read` | |
| Create a board from a template | `POST /boards` | `boards:write` | |
| One board, with lists, labels, custom fields and members | `GET /boards/{id}` | `boards:read` | |
| Change a board | `PATCH /boards/{id}` | `boards:write` | |
| Archive a board | `POST /boards/{id}/archive` | `boards:write` | |
| Restore a board | `POST /boards/{id}/restore` | `boards:write` | |
| A board's lists | `GET /boards/{id}/lists` | `boards:read` | |
| Add a list | `POST /boards/{id}/lists` | `boards:write` | |
| A board's labels | `GET /boards/{id}/labels` | `boards:read` | |
| Add a label | `POST /boards/{id}/labels` | `boards:write` | |
| A board's custom fields | `GET /boards/{id}/custom-fields` | `boards:read` | Custom fields |
| A board's members | `GET /boards/{id}/members` | `boards:read` | |
| A board's activity | `GET /boards/{id}/activity` | `boards:read` | |
| One list | `GET /lists/{id}` | `boards:read` | |
| Change a list | `PATCH /lists/{id}` | `boards:write` | |
| Archive a list | `POST /lists/{id}/archive` | `boards:write` | |
| Restore a list | `POST /lists/{id}/restore` | `boards:write` | |
| List cards | `GET /cards` | `cards:read` | |
| Create a card | `POST /cards` | `cards:write` | |
| One card | `GET /cards/{id}` | `cards:read` | |
| Change a card | `PATCH /cards/{id}` | `cards:write` | |
| Archive a card | `DELETE /cards/{id}` | `cards:write` | |
| Move a card | `POST /cards/{id}/move` | `cards:write` | |
| Mark a card complete | `POST /cards/{id}/complete` | `cards:write` | |
| Mark a card not complete | `POST /cards/{id}/reopen` | `cards:write` | |
| Restore an archived card | `POST /cards/{id}/restore` | `cards:write` | |
| Set a custom field value | `PUT /cards/{id}/custom-fields/{field_id}` | `cards:write` | Custom fields |
| A card's activity | `GET /cards/{id}/activity` | `cards:read` | |
| A card's comments | `GET /cards/{id}/comments` | `cards:read` | Comments |
| Comment on a card | `POST /cards/{id}/comments` | `comments:write` | Comments |
| Edit a comment | `PATCH /comments/{id}` | `comments:write` | Comments |
| Delete a comment | `DELETE /comments/{id}` | `comments:write` | Comments |
| A card's checklists | `GET /cards/{id}/checklists` | `cards:read` | Checklists |
| Add a checklist | `POST /cards/{id}/checklists` | `checklists:write` | Checklists |
| Rename a checklist | `PATCH /checklists/{id}` | `checklists:write` | Checklists |
| Delete a checklist | `DELETE /checklists/{id}` | `checklists:write` | Checklists |
| Add a checklist item | `POST /checklists/{id}/items` | `checklists:write` | Checklists |
| Change or tick an item | `PATCH /checklist-items/{id}` | `checklists:write` | Checklists |
| Delete an item | `DELETE /checklist-items/{id}` | `checklists:write` | Checklists |
| A card's files | `GET /cards/{id}/attachments` | `attachments:read` | Attachments |
| Upload a file | `POST /cards/{id}/attachments` | `attachments:write` | Attachments |
| A file's details | `GET /attachments/{id}` | `attachments:read` | Attachments |
| Delete a file | `DELETE /attachments/{id}` | `attachments:write` | Attachments |
| Download a file | `GET /attachments/{id}/download` | `attachments:read` | Attachments |
| List time entries | `GET /time-entries` | `time:read` | Time tracking |
| Log time | `POST /time-entries` | `time:write` | Time tracking |
| One time entry | `GET /time-entries/{id}` | `time:read` | Time tracking |
| Change a time entry | `PATCH /time-entries/{id}` | `time:write` | Time tracking |
| Delete a time entry | `DELETE /time-entries/{id}` | `time:write` | Time tracking |
| The running timer | `GET /timer` | `time:read` | Time tracking |
| Start the timer | `POST /timer/start` | `time:write` | Time tracking |
| Stop the timer | `POST /timer/stop` | `time:write` | Time tracking |
| List clients | `GET /clients` | `clients:read` | Clients |
| Add a client | `POST /clients` | `clients:write` | Clients |
| One client | `GET /clients/{id}` | `clients:read` | Clients |
| Change a client | `PATCH /clients/{id}` | `clients:write` | Clients |
| A card's client reviews | `GET /cards/{id}/reviews` | `reviews:read` | Client review |
| One review, with its rounds | `GET /reviews/{id}` | `reviews:read` | Client review |
| List notifications | `GET /notifications` | `notifications:read` | Notifications |
| Mark one read | `POST /notifications/{id}/read` | `notifications:read` | Notifications |
| Mark all read | `POST /notifications/read-all` | `notifications:read` | Notifications |
| List your webhooks | `GET /webhooks` | `webhooks:manage` | Webhooks |
| Add a webhook | `POST /webhooks` | `webhooks:manage` | Webhooks |
| One webhook | `GET /webhooks/{id}` | `webhooks:manage` | Webhooks |
| Change a webhook | `PATCH /webhooks/{id}` | `webhooks:manage` | Webhooks |
| Delete a webhook | `DELETE /webhooks/{id}` | `webhooks:manage` | Webhooks |
| Send a test event | `POST /webhooks/{id}/test` | `webhooks:manage` | Webhooks |

Every endpoint can also answer `401`, `403` (`APP_DISABLED`, `INSUFFICIENT_SCOPE`,
`IP_NOT_ALLOWED`) and `429`; they are listed once in
[Conventions & errors](conventions.md#error-codes) and not repeated below. Changes accept an
`Idempotency-Key`, and a `PATCH` of a board, list, card, client or webhook honours `If-Match`: see
[Worked example & advice](best-practices.md).

A path asked with a verb it does not take answers `405 METHOD_NOT_ALLOWED`, with the verbs it does
take in the `Allow` header.

---

## Account

### Who the key acts as

`GET /me` needs no particular permission. It is the first call an integration makes.

```json
{
  "data": {
    "user": { "id": 42, "name": "Emma Clarke", "username": "emma", "email": "emma@example.com", "time_zone": "Europe/London" },
    "key": {
      "id": 7,
      "name": "Contact form",
      "scopes": ["boards:read", "cards:write"],
      "effective_scopes": ["boards:read", "cards:write"]
    }
  }
}
```

`effective_scopes` are the permissions that work right now: their app on, and the owner holding the
site permission they need.

---

## Workspaces and boards

### Workspaces

`GET /workspaces` lists the workspaces the key's owner can see, with their `role` in each (`admin`
or `member`). `GET /workspaces/{id}` returns one.

### List boards

`GET /boards` lists the boards on the owner's boards page: owned, member of, in their workspaces,
and public boards they starred or opened.

| Parameter | Meaning |
|---|---|
| `workspace_id` | Only the boards of this workspace |
| `archived` | `false` (default) open boards only, `true` archived only, `all` both |
| `updated_since`, `limit`, `cursor` | See [Lists and syncing](conventions.md#lists-and-syncing) |

### One board

`GET /boards/{id}` returns the board with its `lists`, `labels`, `custom_fields` and `members` in one
answer, and an `ETag`. Add `include_archived=true` to include archived lists. `custom_fields` is
empty while the Custom fields app is off.

```json
{
  "data": {
    "id": 12,
    "title": "Product Roadmap",
    "description": "",
    "workspace_id": 1,
    "visibility": "workspace",
    "owner_id": 42,
    "client_id": null,
    "role": "admin",
    "archived": false,
    "archived_at": null,
    "url": "https://www.example.com/index.php?option=com_nextboards#/board/12",
    "created_at": "2026-10-02T08:15:00Z",
    "updated_at": "2026-11-20T14:05:00Z",
    "lists": [
      { "id": 40, "board_id": 12, "title": "To do", "color": null, "position": 1, "wip_limit": null, "archived": false, "archived_at": null, "created_at": "2026-10-02T08:15:00Z", "updated_at": "2026-10-02T08:15:00Z" }
    ],
    "labels": [ { "id": 3, "board_id": 12, "title": "Design", "color": "#8e44ad", "position": 1 } ],
    "custom_fields": [],
    "members": [ { "user_id": 42, "name": "Emma Clarke", "username": "emma", "role": "admin" } ]
  }
}
```

`role` is the owner's role on the board (`admin`, `member` or `observer`). A member's `username` is
`null` when the owner may not see usernames.

### Create a board

`POST /boards` creates a board from a template. The answer is `201 Created` with a `Location`
header.

| Field | Meaning |
|---|---|
| `title` | Required |
| `template` | `blank`, `kanban` (default), `scrum`, `bug-tracker`, `content-calendar` or `personal` |
| `workspace_id` | The workspace; 0 or absent for the Default workspace |
| `visibility` | `private`, `workspace` or `public`; absent for the workspace's default |
| `description` | Text |

The owner needs the right to create boards in that workspace.

### Change a board

`PATCH /boards/{id}` takes `title`, `description`, `workspace_id` and `visibility`. Send only what
changes. Changing `visibility` needs board admin and workspace membership (`public`: workspace
admin). Moving to another `workspace_id` needs the right to create boards there.

`POST /boards/{id}/archive` and `POST /boards/{id}/restore` archive and restore it.

### Labels, custom fields, members, activity

- `GET /boards/{id}/labels`, `POST /boards/{id}/labels` (`title`, `color`).
- `GET /boards/{id}/custom-fields`: each field's `id`, `name`, `type` (`text`, `number`, `date`,
  `checkbox` or `dropdown`), its dropdown `options` (`id`, `label`, `color`), `show_on_front` and
  `position`.
- `GET /boards/{id}/members`.
- `GET /boards/{id}/activity`: the board's activity feed, oldest first, with `updated_since`,
  `limit` and `cursor`. Each entry has its `action` (for example `card.created`), `actor`, `data`
  and `created_at`. `data.via` is `api` or `mcp` for changes made with a key.

---

## Lists

| Method and path | What it does |
|---|---|
| `GET /boards/{id}/lists` | The board's lists, in board order; `include_archived=true` for archived ones too |
| `POST /boards/{id}/lists` | Add a list at the end of the board (`title` required, `color`, `wip_limit`) |
| `GET /lists/{id}` | One list, with an `ETag` |
| `PATCH /lists/{id}` | Change `title`, `color` or `wip_limit` (0 or `null` for none) |
| `POST /lists/{id}/archive` | Archive it |
| `POST /lists/{id}/restore` | Restore it |

---

## Cards

### List cards

`GET /cards` without `board_id` lists the cards of every open board the owner is involved in. Open
cards only unless `archived` says otherwise; card templates are never listed.

| Parameter | Meaning |
|---|---|
| `board_id` | Only this board's cards (404 when the owner cannot see it) |
| `list_id` | Only this list's cards |
| `assignee` | `me`, or a user id |
| `completed` | `true` for completed cards only, `false` for open ones |
| `archived` | `false` (default), `true` or `all` |
| `due_before` | Due before this instant (ISO 8601) |
| `due_after` | Due at or after this instant (ISO 8601) |
| `updated_since`, `limit`, `cursor` | See [Lists and syncing](conventions.md#lists-and-syncing) |

### A card

```json
{
  "data": {
    "id": 345,
    "number": 87,
    "board_id": 12,
    "list_id": 40,
    "title": "Call the printer",
    "description": "Ask for the proof by Friday.",
    "position": 3,
    "priority": "high",
    "start_date": null,
    "due": "2026-12-01",
    "due_has_time": false,
    "completed": false,
    "completed_at": null,
    "archived": false,
    "archived_at": null,
    "labels": [ { "id": 3, "title": "Design", "color": "#8e44ad" } ],
    "assignees": [ { "id": 42, "name": "Emma Clarke" } ],
    "custom_fields": { "5": 120, "6": "o3f9a1c2e" },
    "estimate_minutes": null,
    "source": "manual",
    "url": "https://www.example.com/index.php?option=com_nextboards#/board/12/card/345",
    "created_by": 42,
    "created_at": "2026-11-20T14:05:00Z",
    "updated_at": "2026-11-20T14:05:00Z"
  }
}
```

- `due` is a plain day when `due_has_time` is `false`, and a UTC instant when it is `true`.
- `custom_fields` maps a field id to its value: a number, `true`/`false` for a checkbox, the option
  id for a dropdown, `YYYY-MM-DD` for a date, text otherwise.
- `source` says where the card came from: `manual`, `email`, `board`, `checklist` or `import`.

`GET /cards/{id}` returns one card with an `ETag`.

### Create a card

`POST /cards` answers `201 Created` with a `Location` header.

| Field | Meaning |
|---|---|
| `board_id`, `list_id`, `title` | Required |
| `position` | `bottom` (default) or `top` of the list |
| `description` | Markdown |
| `priority` | `low`, `medium`, `high`, `urgent`, or empty |
| `start_date` | `YYYY-MM-DD` |
| `due` | `YYYY-MM-DD` for a whole day, or an ISO 8601 instant with its offset |
| `label_ids` | Labels of the card's board |
| `assignee_ids` | Members of the board |

### Change a card

`PATCH /cards/{id}` takes `title`, `description`, `priority`, `start_date`, `due`, `label_ids` and
`assignee_ids`. Send only what changes. `label_ids` and `assignee_ids` replace the whole set. `null`
clears `start_date` and `due`.

### Move, complete, archive, restore

| Method and path | Body | What it does |
|---|---|---|
| `POST /cards/{id}/move` | `list_id` (required), `board_id`, `after_card_id` or `position` (`top` / `bottom`) | Moves the card to a list. With another `board_id` it moves to that board. `after_card_id` places it right after that card; otherwise it goes to the bottom, or the top with `position: "top"` |
| `POST /cards/{id}/complete` | | Marks it complete |
| `POST /cards/{id}/reopen` | | Marks it not complete |
| `DELETE /cards/{id}` | | Archives the card. It is not deleted |
| `POST /cards/{id}/restore` | `list_id` (optional) | Restores an archived card, into its own list or the one you name |

### Set a custom field value

`PUT /cards/{id}/custom-fields/{field_id}` with `{"value": ...}`: a number, `"YYYY-MM-DD"`,
`true`/`false`, a dropdown option id, or text. `null` clears the field. Needs the Custom fields app.
The answer is the card.

### A card's activity

`GET /cards/{id}/activity`, oldest first, with `updated_since`, `limit` and `cursor`.

---

## Comments

| Method and path | What it does |
|---|---|
| `GET /cards/{id}/comments` | A card's comments, oldest first, paged with `limit` and `cursor` |
| `POST /cards/{id}/comments` | Comment on a card (`body` required) |
| `PATCH /comments/{id}` | Edit your own comment (`body`) |
| `DELETE /comments/{id}` | Delete your own comment, or any comment as board admin |

A comment has `id`, `card_id`, `author` (`id`, `name`), `body`, `created_at` and `updated_at`.

---

## Checklists

| Method and path | What it does |
|---|---|
| `GET /cards/{id}/checklists` | A card's checklists with their items |
| `POST /cards/{id}/checklists` | Add a checklist: `title`, and `items` (at most 50 item titles) |
| `PATCH /checklists/{id}` | Rename it (`title`) |
| `DELETE /checklists/{id}` | Delete it with its items |
| `POST /checklists/{id}/items` | Add an item at the end (`title` required) |
| `PATCH /checklist-items/{id}` | Change `title`, tick or untick (`completed`), set `assignee_id` (a board member) or `due_date` (`YYYY-MM-DD`) |
| `DELETE /checklist-items/{id}` | Delete an item |

---

## Attachments

| Method and path | What it does |
|---|---|
| `GET /cards/{id}/attachments` | A card's files |
| `POST /cards/{id}/attachments` | Upload a file |
| `GET /attachments/{id}` | A file's details |
| `DELETE /attachments/{id}` | Delete a file. A file shown in an open client review cannot be deleted (`409 ATTACHMENT_IN_REVIEW`) |
| `GET /attachments/{id}/download` | Download the file itself |

Upload as `multipart/form-data`, with the file in a field named `file`. The site's own upload rules
apply: the allowed file types and the size limit in **Settings**, and a check of the file's real
content type.

```bash
curl https://www.example.com/api/index.php/v1/nextboards/cards/345/attachments \
  -H "Authorization: Bearer nbk_your_key" \
  -F "file=@proof.pdf"
```

A file has `id`, `card_id`, `filename`, `size`, `mime`, `uploaded_by`, `download_url` and
`created_at`.

---

## Time tracking

Needs the Time tracking app. Money is never sent: rates and amounts stay in the app's own reports.

| Method and path | What it does |
|---|---|
| `GET /time-entries` | Time entries, filtered by `user_id`, `card_id`, `board_id`, `from`, `to` (started at or after / before), `updated_since` |
| `POST /time-entries` | Log time on a card: `card_id` (required), `started_at`, `minutes` (1 to 1440), `note`, `billable` |
| `GET /time-entries/{id}` | One entry |
| `PATCH /time-entries/{id}` | Change `started_at`, `minutes`, `note` or `billable` |
| `DELETE /time-entries/{id}` | Delete an entry |
| `GET /timer` | The owner's running timer, or `null` |
| `POST /timer/start` | Start a timer on a card: `card_id` (required), `note`, `billable` |
| `POST /timer/stop` | Stop the running timer, optionally with a `note` |

`GET /time-entries` lists the owner's own entries. Another `user_id` needs the owner's "see
everyone's time" permission, else `403 FORBIDDEN`. A person has one running timer: starting one
stops the previous one.

---

## Clients

Needs the Clients app. Reading needs the owner's "view clients" permission, adding and changing
"manage clients".

| Method and path | What it does |
|---|---|
| `GET /clients` | Clients; `status` = `active` (default), `archived` or `all`, plus `updated_since` |
| `POST /clients` | Add a client |
| `GET /clients/{id}` | One client, with an `ETag` |
| `PATCH /clients/{id}` | Change a client |

The fields you can send: `name`, `company`, `email`, `phone`, `website`, `notes`, `address`,
`postcode`, `city`, `country`, `vat_number`, `lifecycle`.

---

## Client reviews

Needs the Client review app. Read only.

- `GET /cards/{id}/reviews`: a card's reviews, each with its `status` (`open`,
  `changes_requested`, `approved`, `closed`), `access_mode` (`link` or `login`), `due_date` and
  `expires_at`.
- `GET /reviews/{id}`: one review with its `rounds`.

The review link (a secret) and the contact's details are never sent.

---

## Notifications

Needs the Notifications app.

- `GET /notifications`: the owner's notifications, newest first. `unread=true` for the unread ones
  only. Page with `before_id` = the last `meta.next_before_id`.
- `POST /notifications/{id}/read`: mark one read.
- `POST /notifications/read-all`: mark all read.

---

## Webhooks

Needs the Webhooks app and the owner's **Add webhooks** permission. A key sees and changes only its
owner's webhooks. See [Setting up webhooks](../webhooks/setup.md).

| Method and path | What it does |
|---|---|
| `GET /webhooks` | The owner's webhooks, newest first (at most 20, so no pages) |
| `POST /webhooks` | Add a webhook. The answer carries the signing secret (`whsec_...`) this once |
| `GET /webhooks/{id}` | One webhook, with an `ETag` |
| `PATCH /webhooks/{id}` | Change it; the fields you send are merged over the stored ones. `enabled: false` cancels what waits for a retry |
| `DELETE /webhooks/{id}` | Delete it for good, with its delivery log. Automations that send to it skip that step |
| `POST /webhooks/{id}/test` | Send a signed `ping` now and answer what the receiver said. Not logged as a delivery |

The fields you can send:

| Field | Meaning |
|---|---|
| `url` | `http` or `https`, no user name or password, at most 1024 characters |
| `title` | Up to 100 characters; empty = the address's host |
| `events` | At least one event name, see [Payload data](../webhooks/payload.md#events) |
| `scope` | `all` (default), `workspace` or `boards` |
| `scope_ids` | The workspace or board ids, needed unless `scope` is `all`; only ones the owner can see (at most 50) |
| `enabled` | `true` (default) or `false` |

The test answers:

```json
{ "data": { "success": true, "response_code": 200, "message": "The receiver answered HTTP 200." } }
```
