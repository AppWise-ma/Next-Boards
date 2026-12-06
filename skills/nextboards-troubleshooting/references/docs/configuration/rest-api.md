# REST API

The REST API lets other services and your own scripts read and change your boards. Create cards from a web form, a CRM or a help desk, sync cards with another tool, log time from a time tracker, or build your own reports.

REST API is an app of its own: switch it on in **Configuration → Apps** (it is off on a new site). It works without the other apps. The endpoints for comments, checklists, attachments, custom fields, time tracking, clients, client reviews and notifications answer while their app is on.

---

## A key acts as its owner

Every request carries an **API key**, and each key belongs to one person. The request runs as that person:

- It sees only the workspaces, boards and cards that person can see. A board they cannot see answers "not found", exactly like a board that does not exist.
- It can do only what that person may do, and only what the key's permissions allow.
- Every change is logged in the board's activity under that person's name, followed by **via API**.
- Automations, notifications and due reminders run as if the person had made the change in Next Boards.

Nothing is deleted for good through the API. Deleting a card archives it, and it can be restored.

## Make an API key

1. Open **Configuration → REST API**. Every signed-in user sees it while the REST API app is on: each person makes their own keys.
2. On the **Keys** tab, click **New key**.
3. Give it a name that says what will use it, for example "Contact form" or "Zapier".
4. Under **What the key may do**, tick only what the service needs, or use a **Quick choice**: **Read only**, **Work on cards** or **Everything I may**.
5. Choose when it expires: in 30 days, 90 days, a year, or never.
6. Click **Make key**.

The key is shown **once**. Copy it straight away: anyone who has it can act as you within its permissions, so keep it as safe as a password. A REST API key starts with `nbk_`. A person can hold up to 20 live REST API keys. The key works only on the REST API: the [MCP Server](../configuration/mcp-server.md) has its own keys, and a key of one kind is refused by the other.

### Permissions

| Permission | What it allows |
| --- | --- |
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
| `webhooks:manage` | List, add, change, delete and test your [webhooks](../configuration/webhooks.md) |

`boards:write` includes `boards:read`, and `cards:write` includes `cards:read`. A permission that needs an app, or a site permission its owner does not hold (for example "manage clients"), cannot be ticked and stops working if the app is switched off or the permission is taken away.

## Make a request

The address of every endpoint starts with your site's address followed by `/api/index.php/v1/nextboards`. The **Keys** tab shows it under **REST API base address**, and the **Usage** tab has ready-made examples (who am I, my boards, add a card, change a card safely, move a card):

```
https://www.example.com/api/index.php/v1/nextboards
```

Send the key in the `Authorization` header. Check it with `/me`, which answers who the key acts as and what it may do:

```bash
curl https://www.example.com/api/index.php/v1/nextboards/me \
  -H "Authorization: Bearer nbk_your_key"
```

Create a card at the bottom of a list:

```bash
curl https://www.example.com/api/index.php/v1/nextboards/cards \
  -H "Authorization: Bearer nbk_your_key" \
  -H "Content-Type: application/json" \
  -d '{"board_id": 12, "list_id": 40, "title": "Call the printer", "due": "2026-12-01"}'
```

Get a board's lists, labels and members first with `GET /boards/12`: the ids you need to place a card are there.

Some hosts remove the `Authorization` header before it reaches Joomla. Send the key in an `X-NextBoards-Token` header instead.

## What you can do

| Area | Endpoints |
| --- | --- |
| Account | `GET /me` |
| Workspaces | list, get |
| Boards | list, create from a template, get with its lists, labels, custom fields and members, change, archive, restore, labels, members, activity |
| Lists | list, add, get, change, archive, restore |
| Cards | list with filters (board, list, assignee, completed, due dates, changed since), create, get, change, move (also to another board), complete, reopen, archive, restore, set a custom field value, activity |
| Comments | list, add, edit, delete |
| Checklists | list, add (with items), rename, delete, add an item, change or tick an item, delete an item |
| Attachments | list, upload, get, download, delete |
| Time tracking | list, log, get, change, delete time entries; the running timer, start, stop |
| Clients | list, add, get, change |
| Client reviews | a card's reviews, a review with its rounds (read only) |
| Notifications | list, mark one read, mark all read |

Every endpoint, field and answer is described in the OpenAPI file that ships with Next Boards, at `https://www.example.com/media/com_nextboards/openapi.yaml`. Open it in an API tool such as Postman, Insomnia or Swagger Editor to try the endpoints, or generate a client library from it.

## Answers

- An answer is JSON: `{"data": ...}`. A list adds `"meta": {"limit", "next_cursor"}`: ask again with `cursor=` set to `next_cursor` until it is `null`. Up to 100 items a page (`limit=`).
- To sync, pass `updated_since=` with the time of your last sync: you get only what changed since.
- Times are in UTC, for example `2026-11-20T14:05:00Z`. A due date without a time, a start date and a checklist item's day are a plain day (`2026-12-01`), never moved by a time zone. When you send a due time, include its offset (`2026-12-02T15:00:00+01:00`).
- An error is `{"errors": [{"title", "code"}], "meta": {"request_id"}}`. A field that is wrong is named in `source.pointer`. A field the endpoint does not know is refused, so a typo never passes silently.
- Every answer carries an `X-Request-Id` header. Quote it when you ask for support.

### Safe retries

- Send an `Idempotency-Key` header (any unique text) with a change. If the connection drops and you send the same request again with the same key, you get the first answer back instead of a second card.
- Reading a board, list, card or client gives an `ETag` header. Send it back in `If-Match` with a change: if someone changed the record in the meantime, the change is refused (`412`) and nothing is overwritten.

## Limits

- Each key can make 600 reads and 120 changes a minute (a Super User can change both, see below). Over that, the answer is `429` with a `Retry-After` header saying how many seconds to wait.
- An address that sends 30 wrong keys in 10 minutes is refused for the rest of that time, a good key included.
- A request body can be up to 256 KB. Uploads follow the attachment rules in **Settings** (file types and size).

## Revoke a key

Click **Revoke** next to a key. Everything that uses it loses access at once. You can also switch a key off and on again in its settings. A key stops working when it expires, when its owner's Joomla account is blocked or deleted, and while the REST API app is switched off (keys are kept and work again when it is switched back on).

Only a fingerprint (SHA-256) of each key is stored, never the key itself.

## For Super Users

- **Show everyone's** on the **Keys** tab lists the keys of every person on the site, and you can revoke any of them.
- **Settings** sets the limits of the REST API:
  - **Rate limits per key**: **Reads per minute** (600 by default) and **Changes per minute** (120 by default). 0 = no limit.
  - **Wrong keys**: how many wrong keys one address may send (30) within how many minutes (10) before it is refused for every request.
  - **Allowed addresses**: one address or range (CIDR) per line. Empty means any address; others get `403` whatever the key.
  - **Browser origins (CORS)**: the web sites whose pages may call the API from a browser, one per line, or `*` for any. Empty (the default) allows server-to-server calls only, the safest. A key put in a web page can be read by anyone who opens it, so only do this with a read-only key made for that purpose.
- **Health** checks the set-up step by step: the app is on, the "Web Services - Next Boards" plugin is on (**Switch it on** if not), the web server passes the `Authorization` header to PHP (**Check now** sends a test request), the site is served over HTTPS, a key exists, and an integration has called the API.

## Troubleshooting

**401 `INVALID_KEY`.** The key is missing, mistyped, revoked, switched off or expired. Check that the whole key was copied (it starts with `nbk_`). A key starting with `nbm_` is an MCP key and is refused here. If the key is right, your host may strip the `Authorization` header (the **Health** tab tells you): use `X-NextBoards-Token`.

**403 `APP_DISABLED`.** The REST API app, or the app the endpoint belongs to (`meta.app` names it), is switched off. A Super User can switch it on in **Configuration → Apps**.

**403 `IP_NOT_ALLOWED`.** A Super User has set **Allowed addresses** in **Settings**, and the computer calling the API is not in the list.

**404 for every address under `/api/index.php/v1/nextboards`.** The "Web Services - Next Boards" plugin is off. A Super User can switch it on from the **Health** tab.

**403 `INSUFFICIENT_SCOPE`.** The key does not have the permission the endpoint needs (`meta.required_scope` names it). Edit the key and tick it.

**404 `NOT_FOUND` for a board you know exists.** The key's owner cannot see that board. Open it in Next Boards as that person: if they cannot open it either, a board admin has to add them.

**406 Not Acceptable.** Send `Accept: application/json`, or no `Accept` header at all.
