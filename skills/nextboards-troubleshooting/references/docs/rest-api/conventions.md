# Conventions & errors

## Conventions

**Base URL.**

```http
https://www.example.com/api/index.php/v1/nextboards
```

The REST API runs on Joomla's Web Services application. If Joomla is installed in a subfolder, the
subfolder comes before `/api`.

**Response envelope.** Every answer is JSON:

```json
{ "data": { "id": 345, "title": "Call the printer" } }
```

A list adds `meta`, with the paging:

```json
{ "data": [], "meta": { "limit": 25, "next_cursor": "WyIyMDI2LTExLTIwIDE0OjA1OjAwIiwzNDVd" } }
```

The payload you want is always in **`data`**.

**Request bodies.** A change (`POST`, `PATCH`, `PUT`) takes a JSON object with
`Content-Type: application/json`, up to 256 KB. A body wrapped as `{"data": {...}}` is read the
same way. A field the endpoint does not know is refused (`422`, the field named in `source.pointer`),
so a typo never passes silently. A `PATCH` takes only the fields that change; the others stay as
they are. Uploads are the exception: they are sent as `multipart/form-data` (see
[Endpoint details](endpoint-details.md#attachments)).

**Accept header.** Send `Accept: application/json`, or no `Accept` header at all. Joomla answers
`406 Not Acceptable` to a request whose `Accept` header names no format the API serves.

**Times.**

- An instant is ISO 8601 in UTC, for example `2026-11-20T14:05:00Z`.
- A due date without a time, a start date and a checklist item's day are a plain day
  (`2026-12-01`), never moved by a time zone. A card's `due_has_time` says which kind its `due` is.
- When you send a due time, include its offset (`2026-12-02T15:00:00+01:00`). It is stored in UTC.
- `GET /me` gives the key owner's time zone as `user.time_zone`, for showing times the way they see
  them in Next Boards. See [Time zones](../configuration/time-zones.md).

**Ids** are integers. A missing value is `null`.

**Links.** Boards and cards carry a `url`: the address that opens them in Next Boards.

---

## Lists and syncing

The list endpoints of workspaces, boards, cards, time entries and clients return records **oldest
change first**, a page at a time. Comments and activity page the same way, oldest first by when they
were written.

| Parameter | Meaning |
|---|---|
| `limit` | Page size, 1 to 100, default 25. A larger value is clamped to 100; `meta.limit` says what was used |
| `cursor` | `meta.next_cursor` from the previous page. Pass it back exactly, never build one |
| `updated_since` | Only what changed (for activity: what happened) at or after this instant (ISO 8601). On boards, cards, time entries, clients and activity |

`meta.next_cursor` is `null` on the last page. A cursor marks a position, not a page number, so
records changing while you page do not make you skip or repeat any. A cursor that is not one you
were given is `400 INVALID_CURSOR`.

**To keep another system in sync:**

1. The first time, fetch everything: follow `next_cursor` until it is `null`.
2. Remember the largest `updated_at` you received.
3. Next time, pass that value as `updated_since` and follow the cursor again.

You will see the last record of the previous run again (the filter is "at or after"); skip it by
its `id`. Use [webhooks](../webhooks/setup.md) to learn that something changed, and the lists to
catch up after downtime.

Two lists page differently:

- **Notifications** are newest first. The answer's `meta.next_before_id` goes into `before_id` for
  the next page; it is `null` on the last page.
- **Webhooks** have no pages: a person has at most 20.

The lists of a board's lists, labels, custom fields and members, and of a card's checklists,
attachments and reviews, come whole, without paging.

---

## Errors

**Errors carry a real HTTP status.** Check the status, then read the `code`.

Every failure has the same shape:

```json
{
  "errors": [
    {
      "title": "This API key may not do this: it needs the \"cards:write\" permission.",
      "code": "INSUFFICIENT_SCOPE",
      "meta": { "required_scope": "cards:write" }
    }
  ],
  "meta": { "request_id": "req_3f9c2a71b0d84e6f5a1c2b3d" }
}
```

- `title` is for people. Do not match on it; it can change.
- `code` is stable. Match on it.
- `meta` on an error adds detail where there is some (which permission, which app, which verbs).
- `source.pointer` on a validation error names the field, as a JSON Pointer into your body.
- `meta.request_id` identifies the request. Every answer, success or not, also carries it as an
  `X-Request-Id` header. Send your own `X-Request-Id` (letters, digits and `._:-`, up to 128
  characters) and it is used instead. Quote it when you ask for support.

A validation failure lists every bad field at once:

```json
{
  "errors": [
    { "title": "Required.", "code": "VALIDATION_FAILED", "source": { "pointer": "/title" } },
    { "title": "Unknown field. Allowed: title, color, wip_limit.", "code": "VALIDATION_FAILED", "source": { "pointer": "/colour" } }
  ],
  "meta": { "request_id": "req_bcae61c3ca148421d5a11559" }
}
```

### Error codes

| Status | `code` | When |
|---|---|---|
| `400` | `INVALID_CURSOR` | A `cursor` that is not a `next_cursor` you were given |
| `400` | `INVALID_IDEMPOTENCY_KEY` | An `Idempotency-Key` longer than 255 characters |
| `401` | `INVALID_KEY` | The key is missing, mistyped, revoked, switched off or expired, its owner's account is blocked, not activated or deleted, or it is an MCP key. The answer carries `WWW-Authenticate: Bearer realm="Next Boards"` |
| `403` | `APP_DISABLED` | The REST API app, or the app the endpoint belongs to, is switched off; `meta.app` names it |
| `403` | `IP_NOT_ALLOWED` | A Super User set **Allowed addresses**, and the calling address is not in the list |
| `403` | `INSUFFICIENT_SCOPE` | The key does not have the permission; `meta.required_scope` names it |
| `403` | `FORBIDDEN` | The key's owner may not do this on that board or record (for example reading another person's time entries) |
| `404` | `NOT_FOUND` | No such record, or one the key's owner cannot see |
| `405` | `METHOD_NOT_ALLOWED` | The path exists but not with that verb; the `Allow` header and `meta.allow` list the verbs it takes |
| `409` | `IDEMPOTENCY_IN_PROGRESS` | A request with the same `Idempotency-Key` is still running; `Retry-After: 1` |
| `409` | `CONFLICT` | The change clashes with the current state |
| `412` | `PRECONDITION_FAILED` | The record changed since the `ETag` you sent in `If-Match` |
| `413` | `PAYLOAD_TOO_LARGE` | The body is larger than 256 KB |
| `415` | `UNSUPPORTED_MEDIA_TYPE` | A JSON body without `Content-Type: application/json` |
| `422` | `VALIDATION_FAILED` | One error per invalid or unknown field, with `source.pointer` |
| `422` | `INVALID_JSON` | The body is not a JSON object |
| `422` | `IDEMPOTENCY_MISMATCH` | The `Idempotency-Key` was already used for a different request |
| `429` | `RATE_LIMITED` | Too many requests for the key, or too many wrong keys from the address; wait `Retry-After` seconds |
| `500` | `SERVER_ERROR` | Something failed on the server |

Where Next Boards has a more precise reason, the `code` says so instead of the general one, for
example `403 INBOX_BOARD` (a personal Inbox takes no board-level changes) or `409
ATTACHMENT_IN_REVIEW` (a file shown in an open client review cannot be deleted). Match on the codes
you handle and treat any other code by its status.

A `500` is deliberately vague; the real error is written to the site's log file
`com_nextboards.errors.php`.

---

## CORS

By default the API answers server-to-server calls only: no browser page on another site may call
it. A Super User can list the web sites that may, under **Browser origins (CORS)** on the
**Settings** tab of **Configuration → REST API**: one origin per line, or `*` for any.

For a listed origin, answers carry:

```http
Access-Control-Allow-Origin: https://www.example.com
Access-Control-Expose-Headers: ETag, Location, Retry-After, X-Request-Id
Vary: Origin
```

A preflight `OPTIONS` request is answered with `204`. For a listed origin, while the REST API app is
on, it allows the methods `GET, POST, PUT, PATCH, DELETE` and the headers `Authorization,
Content-Type, Idempotency-Key, If-Match, X-NextBoards-Token`, cached for 600 seconds. Any other
origin gets a bare `204`, which the browser reads as "no".

> **A key put in a web page can be read by anyone who opens it.** CORS is enforced by browsers, not
> by your server, and a key lifted from a page works from anywhere. Only allow an origin with a
> read-only key made for that purpose, or call the API from your own server.

---

## OpenAPI

The REST API ships a machine-readable description in **OpenAPI 3.1**, and **your own site serves
it**:

```http
https://www.example.com/media/com_nextboards/openapi.yaml
```

That is the copy installed with your version of Next Boards, so it describes the API that site
exposes: every endpoint, field and answer, with the permission (`x-scope`) and the app (`x-app`) each
endpoint needs. Open it in an API tool such as Postman, Insomnia or Swagger Editor to try the
endpoints, or generate a client library from it.

Point the `host` server variable at your site (and `basePath` at its subfolder, if any). Both ways
of sending the key are declared (`Authorization: Bearer` and `X-NextBoards-Token`).
