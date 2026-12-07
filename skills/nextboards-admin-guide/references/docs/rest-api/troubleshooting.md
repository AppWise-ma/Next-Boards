# Troubleshooting the API

What happens when something is switched off or refused, and what to do about it. Every error answer
carries a `code` and a `request_id`; start from the code.

---

## 401 INVALID_KEY

The key is missing, mistyped, revoked, switched off or expired, or its owner's Joomla account is
blocked, not yet activated or deleted. Check that the whole key was copied (it starts with `nbk_`).
A key starting with `nbm_` is an MCP key and is refused here: make a REST API key on the **Keys** tab
of **Configuration → REST API**.

If the key is right, your host may strip the `Authorization` header (the **Health** tab tells you):
send the key in `X-NextBoards-Token` instead. See
[Getting started](getting-started.md#when-the-web-server-drops-the-authorization-header).

---

## 403 APP_DISABLED

The REST API app, or the app the endpoint belongs to, is switched off. `meta.app` names it:

```json
{ "errors": [ { "title": "This part of Next Boards is switched off on this site.", "code": "APP_DISABLED", "meta": { "app": "time_tracking" } } ], "meta": { "request_id": "req_3f9c2a71b0d84e6f5a1c2b3d" } }
```

With `meta.app` = `api` every endpoint refuses; otherwise only that app's endpoints do, and the rest
keep working. A Super User can switch it on in **Configuration → Apps**. Keys are kept while the
REST API app is off and work again when it is switched back on. Which app each endpoint needs is in
the table on [Endpoint details](endpoint-details.md).

---

## 403 IP_NOT_ALLOWED

A Super User has set **Allowed addresses** in **Settings**, and the computer calling the API is not
in the list.

---

## 403 INSUFFICIENT_SCOPE

The key does not have the permission the endpoint needs. `meta.required_scope` names it:

```json
{ "errors": [ { "title": "This API key may not do this: it needs the \"cards:write\" permission.", "code": "INSUFFICIENT_SCOPE", "meta": { "required_scope": "cards:write" } } ], "meta": { "request_id": "req_bcae61c3ca148421d5a11559" } }
```

Edit the key and tick it. If you cannot tick it, its app is off or you do not hold the site
permission it needs (for example "manage clients"). A key that held the permission loses it the same
way: `GET /me` shows what works now under `effective_scopes`.

---

## 403 FORBIDDEN or another 403 code

The key's owner may not do this. A board observer cannot change cards, for example, and reading
another person's time entries needs the "see everyone's time" permission. A board admin or a Super
User can give the person the role they need. `INBOX_BOARD` means the request tried a board-level
change on a personal Inbox.

---

## 404 for every address under /api/index.php/v1/nextboards

The "Web Services - Next Boards" plugin is off. A Super User can switch it on from the **Health**
tab, or under **System → Plugins**.

---

## 404 NOT_FOUND for a board you know exists

The key's owner cannot see that board. Open it in Next Boards as that person: if they cannot open it
either, a board admin has to add them.

---

## 405 METHOD_NOT_ALLOWED

The path exists but not with that verb, for example `DELETE /boards/12`. The `Allow` header lists
the verbs it does take. Boards and lists are archived with `POST .../archive`, not deleted.

---

## 406 Not Acceptable

Send `Accept: application/json`, or no `Accept` header at all.

---

## 409 CONFLICT

The change clashes with the current state. The `code` often says why, for example
`ATTACHMENT_IN_REVIEW` (the file is shown in a client review that is still open). Read the record
again and decide.

---

## 412 PRECONDITION_FAILED

The record changed since you read it: your `If-Match` no longer matches its `ETag`. Read it again,
check the change still makes sense, and retry with the new `ETag`.

---

## 413, 415 or 422 INVALID_JSON on a change

Send the body as a JSON object (not an array or a string), with `Content-Type: application/json`,
under 256 KB. Uploads are the exception: `multipart/form-data` with the file in a field named
`file`.

---

## 422 VALIDATION_FAILED

One error per field, each with its `source.pointer`. A field the endpoint does not know is refused
too, with the allowed fields in the title: check the spelling. A `PATCH` with no field at all is
refused with the pointer `/`.

---

## 429 RATE_LIMITED

Read the `Retry-After` header and wait that many seconds; nothing ran, so the request is safe to
repeat. The cause is one of:

- The key used its budget for the minute (600 reads or 120 changes by default). Slow down, or ask a
  Super User to raise **Reads per minute** or **Changes per minute** in **Settings**.
- **30 wrong keys from the same address in 10 minutes.** The address is then refused for the rest of
  that time, even with a good key. This is usually an integration still sending an old or revoked
  key in a loop: fix the key, then wait.

---

## Something else

For a `500`, the real error is in the site's log file `com_nextboards.errors.php`, at the time of
the request. When you ask for support, include the request's `X-Request-Id`.
