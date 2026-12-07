# Worked example & advice

## A worked example

A contact form that files each message as a card, end to end. The key needs `boards:read` and
`cards:write`.

```bash
BASE="https://www.example.com/api/index.php/v1/nextboards"
AUTH="Authorization: Bearer $NB_KEY"

# 1. Who does the key act as, and what may it do?
curl -s "$BASE/me" -H "$AUTH" | jq '.data.key.effective_scopes'

# 2. Which boards can it see?
curl -s "$BASE/boards" -H "$AUTH" | jq '.data[] | {id, title}'

# 3. The lists, labels and members of board 12: the ids a card needs.
curl -s "$BASE/boards/12" -H "$AUTH" | jq '.data | {lists: [.lists[] | {id, title}], labels: [.labels[] | {id, title}]}'

# 4. Create the card (201 Created). The Idempotency-Key makes a retry safe.
curl -s -X POST "$BASE/cards" -H "$AUTH" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: contact-form-2026-11-20-0042" \
  -d '{"board_id": 12, "list_id": 40, "title": "Call the printer", "label_ids": [3], "due": "2026-12-01"}' \
  | jq '.data | {id, number, url}'

# 5. Later: move it to the "Done" list (id 43) and mark it complete.
curl -s -X POST "$BASE/cards/345/move" -H "$AUTH" \
  -H "Content-Type: application/json" -d '{"list_id": 43}'
curl -s -X POST "$BASE/cards/345/complete" -H "$AUTH"
```

---

## Retrying safely: Idempotency-Key

A request can time out after the server did the work. Retried blindly, a `POST /cards` that actually
succeeded creates a second card.

Send an `Idempotency-Key` header with every change (`POST`, `PATCH`, `PUT`, `DELETE`): any unique
text up to 255 characters, such as a UUID you make once per action and keep until you have an answer.

- **Same key, same request**: you get the first answer back, unchanged, with the header
  `Idempotent-Replayed: true`. Nothing happens a second time.
- **Same key, different request**: `422 IDEMPOTENCY_MISMATCH`. A key belongs to one request.
- **Same key while the first is still running**: `409 IDEMPOTENCY_IN_PROGRESS` with
  `Retry-After: 1`. Wait and retry with the same key.
- **The first attempt failed with a 5xx**: the key is freed, so the retry runs for real.

Keys are kept for **24 hours** and belong to the API key that sent them, so two integrations never
collide. Make a new key for each new action; reuse it only to retry that action.

---

## Concurrent changes: ETag and If-Match

People in Next Boards and your integration can change the same card at the same moment. Without care,
the last write silently wins.

Reading a board, list, card, client or webhook gives an `ETag` header. Send it back as `If-Match`
with your `PATCH`:

```bash
ETAG=$(curl -sI "$BASE/cards/345" -H "$AUTH" | grep -i '^etag:' | cut -d' ' -f2- | tr -d '\r')

curl -s -X PATCH "$BASE/cards/345" -H "$AUTH" \
  -H "Content-Type: application/json" -H "If-Match: $ETAG" \
  -d '{"priority": "urgent"}'
```

If someone changed the record since you read it, the answer is `412 PRECONDITION_FAILED` with the
current `ETag`, and nothing is written: read it again, decide, and retry with the new `ETag`. Without
`If-Match`, the change simply applies. The `ETag` comes from the record's content, so two changes in
the same second still get different tags.

---

## Limits

| Limit | Default | Applies to |
|---|---|---|
| Reads | 600 per minute | Each key |
| Changes | 120 per minute | Each key |
| Wrong keys | 30 per 10 minutes, then refused for the rest of that time | Each address |
| Request body | 256 KB | Each request |
| Uploads | The attachment rules in **Settings** (file types and size) | Each file |

A Super User can change the first three on the **Settings** tab of **Configuration → REST API**
(0 = no limit for the rates).

A `429 RATE_LIMITED` always has a `Retry-After` header in seconds, and nothing ran, so the request is
safe to repeat after the wait.

The wrong-key lockout refuses **every** request from that address, a good key included. An
integration that sends an old or revoked key in a loop locks itself out the same way: fix the key,
then wait.

---

## Practical advice

- **One key per integration, only the permissions it needs.** A key that can only create cards is a
  small loss if it leaks. Name keys after the integration so the key list makes sense.
- **Read a board once, then work with its ids.** `GET /boards/{id}` gives the lists, labels, custom
  fields and members in one answer.
- **Use webhooks to learn that something changed**, and the API to read it. Polling a list on a
  timer is slower and heavier; use `updated_since` to catch up after downtime instead.
- **Archive, do not delete.** `DELETE /cards/{id}` archives the card; `POST /cards/{id}/restore`
  brings it back.
- **Expect what the app expects.** Writes run through the same rules as Next Boards: board roles,
  validation, automations and notifications all apply.

---

## Security notes

- **Treat a key as a password.** Anyone holding it can do what its permissions allow, as you.
- **Keep it on your server.** Never put a key in a web page or a mobile app. See the warning under
  [CORS](conventions.md#cors).
- **Use HTTPS.** The key travels with every request. The **Health** tab warns when the site is
  served over plain HTTP.
- **Revoke on suspicion.** One click on the **Keys** tab; everything that uses the key loses access
  at once.
- **Let keys expire.** Choose 30 or 90 days for a key you only need for a while.
- **Narrow the callers.** A Super User can limit the API to some addresses with **Allowed
  addresses**.
- **Switch the REST API app off when nothing uses it.** Keys are kept and work again when it is
  switched back on.

---

## See also

- [Webhooks](../webhooks/setup.md): events sent from Next Boards
- [Troubleshooting](troubleshooting.md): when a request is refused
- [App Manager](../configuration/app-manager.md): switching the apps on
- [Automation](../features/automation.md): rules that run on changes made through the API too
- [MCP Server](../configuration/mcp-server.md): the same boards for AI assistants
