# Getting started with the REST API

The REST API lets other services and your own scripts read and change your boards. Create cards
from a web form, a CRM or a help desk, sync cards with another tool, log time from a time tracker,
or build your own reports.

**It is off by default.** REST API is an app of its own: switch it on in **Configuration → Apps**
(it is off on a new site). It works without the other apps.

What it covers:

| Group | You can |
|---|---|
| Account | Ask who the key acts as and what it may do (`GET /me`) |
| Workspaces | List them, read one |
| Boards | List, create from a template, read with its lists, labels, custom fields and members, change, archive, restore, add labels, read the activity |
| Lists | List, add, read, change, archive, restore |
| Cards | List with filters, create, read, change, move (also to another board), complete, reopen, archive, restore, set a custom field value, read the activity |
| Comments | List, add, edit, delete |
| Checklists | List, add (with items), rename, delete, add an item, change or tick an item, delete an item |
| Attachments | List, upload, read, download, delete |
| Time tracking | List, log, read, change and delete time entries; read, start and stop the timer |
| Clients | List, add, read, change |
| Client reviews | A card's reviews, a review with its rounds (read only) |
| Notifications | List, mark one read, mark all read |
| Webhooks | List, add, read, change, delete and test your [webhooks](../webhooks/setup.md) |

The endpoints for comments, checklists, attachments, custom fields, time tracking, clients, client
reviews, notifications and webhooks answer while their app is on.

Nothing is deleted for good through the API. Deleting a card archives it, and it can be restored.

---

## A key acts as its owner

Every request carries an **API key**, and each key belongs to one person. The request runs as that
person:

- It sees only the workspaces, boards and cards that person can see. A board they cannot see
  answers "not found", exactly like a board that does not exist.
- It can do only what that person may do, and only what the key's permissions allow.
- Every change is logged in the board's activity under that person's name, followed by **via API**.
- Automations, notifications and due reminders run as if the person had made the change in Next
  Boards.

---

## Enabling it

1. Open **Configuration → Apps** and switch on **REST API**.
2. Open **Configuration → REST API**. Every signed-in user sees it while the REST API app is on: each
   person makes their own keys.
3. Make a key on the **Keys** tab (see below).
4. A Super User can open the **Health** tab to check the set-up step by step (see
   [For Super Users](#for-super-users)).

The addresses under `/api/index.php/v1/nextboards` are provided by the "Web Services - Next Boards"
plugin. If it is off, every one of them answers 404.

---

## API keys

**Make a key.**

1. Open **Configuration → REST API**.
2. On the **Keys** tab, click **New key**.
3. Give it a name that says what will use it, for example "Contact form" or "Zapier".
4. Under **What the key may do**, tick only what the service needs, or use a **Quick choice**:
   **Read only**, **Work on cards** or **Everything I may**.
5. Choose when it expires: in 30 days, 90 days, a year, or never.
6. Click **Make key**.

**The key is shown once.** Copy it straight away: anyone who has it can act as you within its
permissions, so keep it as safe as a password. Only a fingerprint (SHA-256) of each key is stored,
never the key itself, so it cannot be shown again.

A REST API key starts with `nbk_`. A person can hold up to 20 live REST API keys. The key works only
on the REST API: the [MCP Server](../configuration/mcp-server.md) has its own keys, and a key of one
kind is refused by the other.

### Permissions

| Permission | What it allows |
|---|---|
| `boards:read` | See workspaces, boards, lists, labels, custom fields, members and activity |
| `boards:write` | Create and change boards, lists and labels, archive and restore them |
| `cards:read` | See cards, their checklists, comments and activity |
| `cards:write` | Create, change, move, complete, archive and restore cards, set custom field values |
| `comments:write` | Write, edit and delete your comments |
| `checklists:write` | Add checklists and items, tick items |
| `attachments:read` / `attachments:write` | Download / upload and delete files |
| `time:read` / `time:write` | See / log time, start and stop the timer |
| `clients:read` / `clients:write` | See / add and change clients |
| `reviews:read` | See client reviews |
| `notifications:read` | Read your notifications and mark them read |
| `webhooks:manage` | List, add, change, delete and test your [webhooks](../webhooks/setup.md) |

A write permission includes the read permission of the same area: `boards:write` includes
`boards:read`, `cards:write` includes `cards:read`, and the same goes for attachments, time and
clients.

A permission that needs an app, or a site permission its owner does not hold (for example "manage
clients"), cannot be ticked. It stops working if the app is switched off or the permission is taken
away from the owner, and starts again when it comes back. `GET /me` lists the permissions that work
right now as `effective_scopes`.

### Revoke, switch off, expiry

Click **Revoke** next to a key. Everything that uses it loses access at once. You can also switch a
key off and on again in its settings.

A key stops working:

- when it expires,
- when its owner's Joomla account is blocked, not yet activated or deleted,
- while the REST API app is switched off (keys are kept and work again when it is switched back on).

---

## Authentication

Send the key in the `Authorization` header:

```http
Authorization: Bearer nbk_your_key
```

Some hosts remove the `Authorization` header before it reaches Joomla. Send the key in an
`X-NextBoards-Token` header instead:

```http
X-NextBoards-Token: nbk_your_key
```

---

## Your first requests

The address of every endpoint starts with your site's address followed by
`/api/index.php/v1/nextboards`. The **Keys** tab shows it under **REST API base address**, and the
**Usage** tab has ready-made examples (who am I, my boards, add a card, change a card safely, move a
card):

```http
https://www.example.com/api/index.php/v1/nextboards
```

Check the key with `/me`, which answers who the key acts as and what it may do:

```bash
curl https://www.example.com/api/index.php/v1/nextboards/me \
  -H "Authorization: Bearer nbk_your_key"
```

Get a board's lists, labels and members with `GET /boards/12`: the ids you need to place a card are
there. Then create a card at the bottom of a list:

```bash
curl https://www.example.com/api/index.php/v1/nextboards/cards \
  -H "Authorization: Bearer nbk_your_key" \
  -H "Content-Type: application/json" \
  -d '{"board_id": 12, "list_id": 40, "title": "Call the printer", "due": "2026-12-01"}'
```

Every endpoint, field and answer is described in the OpenAPI file that ships with Next Boards, at
`https://www.example.com/media/com_nextboards/openapi.yaml`. See
[Conventions & errors](conventions.md#openapi).

---

## Rate limits

Each key can make 600 reads and 120 changes a minute (a Super User can change both). Over that, the
answer is `429` with a `Retry-After` header saying how many seconds to wait. An address that sends
30 wrong keys in 10 minutes is refused for the rest of that time, a good key included. See
[Worked example & advice](best-practices.md#limits).

---

## For Super Users

- **Show everyone's** on the **Keys** tab lists the keys of every person on the site, and you can
  revoke any of them.
- **Settings** sets the limits of the REST API:
  - **Rate limits per key**: **Reads per minute** (600 by default) and **Changes per minute** (120
    by default). 0 = no limit.
  - **Wrong keys**: how many wrong keys one address may send (30) within how many minutes (10)
    before it is refused for every request.
  - **Allowed addresses**: one address or range (CIDR) per line. Empty means any address; others get
    `403` whatever the key.
  - **Browser origins (CORS)**: the web sites whose pages may call the API from a browser, one per
    line, or `*` for any. Empty (the default) allows server-to-server calls only, the safest. See
    [CORS](conventions.md#cors).
- **Health** checks the set-up step by step: the app is on, the "Web Services - Next Boards" plugin
  is on (**Switch it on** if not), the web server passes the `Authorization` header to PHP
  (**Check now** sends a test request), the site is served over HTTPS, a key exists, and an
  integration has called the API.

### When the web server drops the Authorization header

Some hosts remove the `Authorization` header, and then every key is refused with `401`. The
**Health** tab finds out with one test request. If it fails, clients can send the key in the
`X-NextBoards-Token` header instead, or the host can pass `Authorization` on (Apache: `CGIPassAuth
On`, or the RewriteRule for `HTTP_AUTHORIZATION` in Joomla's `.htaccess`).

---

## Next

- [Conventions & errors](conventions.md): answers, paging, times and every error code
- [Endpoint details](endpoint-details.md): every endpoint with its permission and app
- [Worked example & advice](best-practices.md): safe retries, concurrent changes and limits
- [Troubleshooting](troubleshooting.md): when a request is refused
