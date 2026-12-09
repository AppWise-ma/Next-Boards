# Pabbly Connect integration

Connect Pabbly Connect to Next Boards, the Kanban board for Joomla, to link your boards with your
other apps without writing code. Next Boards sends board events to a Pabbly workflow as they
happen, and a workflow can create, move or comment on cards through the Next Boards REST API.

Next Boards has no app of its own in Pabbly Connect. You use Pabbly's general tools: the **Webhook
by Pabbly** trigger to receive events, and **API by Pabbly** to call the REST API.

## What you can do

- **New card → Google Sheets.** Add a row for every card created on a board.
- **Payment → card.** A payment or a new subscriber in another app creates a card for the team.
- **Review approved → e-mail.** When a client approves a review, send the team an e-mail.
- **Card due date changed → calendar.** Keep an outside calendar in step with due dates.

## Before you start

- In Next Boards, open **Configuration → Apps** and switch on **Webhooks** and **REST API**. Both
  are off on a new site.
- You need to be a Super User or hold the site permission **Add webhooks** (under **Webhooks** in
  **Configuration → Site permissions**).
- A Pabbly Connect account. Pabbly counts action steps as tasks; triggers and internal steps such
  as filters are not counted. The Free plan has 100 tasks a month.

## Send board events to Pabbly Connect

1. In Pabbly Connect, create a workflow. For the trigger, choose **Webhook by Pabbly** and copy the
   webhook address.
2. In Next Boards, open **Configuration → Webhooks** and click **Add webhook**.
3. Paste the address into **Address** and give it a **Name**, for example "Pabbly: new cards".
4. Under **Events to send**, tick for example **A card is created**.
5. Choose **Which boards**, click **Add webhook**, copy the signing secret and click **I have
   copied it**.
6. In Pabbly, start capturing the webhook response, then create a card on a covered board. Pabbly
   shows the fields it received. (**Send test** in Next Boards sends only a `ping`, with no card.)
7. Map the fields in your action steps:

| What you want | Field in the payload |
|---|---|
| The event | `type` |
| Card title | `data.card.title` |
| Card description | `data.card.description` |
| Due date | `data.card.due` (a day such as `2026-12-01`, or an instant when `data.card.due_has_time` is `true`) |
| Link to the card | `data.card.url` |
| Who did it | `data.actor.name` |

8. If the webhook sends several events, add a filter on `type`. Save and turn the workflow on.

## Create cards from Pabbly Connect

1. In Next Boards, open **Configuration → REST API**, click **New key**, name it "Pabbly" and use
   the **Quick choice** **Work on cards**. Click **Make key** and copy the key: it is shown once.
2. Read `GET /boards/{id}` once to find the list, label and member ids.
3. In your Pabbly workflow, add an action step with **API by Pabbly**.
4. Choose the `POST` method and the address
   `https://www.example.com/api/index.php/v1/nextboards/cards`.
5. Authenticate with a bearer token (your `nbk_` key), or add the header
   `Authorization: Bearer nbk_your_key` yourself.
6. Send the body as JSON:

```json
{
  "board_id": 12,
  "list_id": 40,
  "title": "Welcome call: Jane Smith",
  "description": "New subscriber on the Pro plan.",
  "due": "2026-12-03"
}
```

The answer is `201 Created` with the card in `data`. For later steps:

- `POST /cards/{id}/move` with `{"list_id": 43}` moves it.
- `POST /cards/{id}/complete` marks it complete.
- `POST /cards/{id}/comments` with `{"body": "..."}` comments on it (needs the Comments app).
- `PATCH /cards/{id}` with only the fields that change updates it.

See [Endpoint details](../rest-api/endpoint-details.md) for every field.

## Good to know

- **Signatures.** Pabbly can skip the signature check. If you need it, see
  [Verifying signatures](../webhooks/signatures.md); it needs the raw body and the
  `webhook-signature` header.
- **Retries and duplicates.** Without a 2xx answer within 5 seconds, Next Boards tries again, up to
  8 times over about two days, with the same `id` each time. A retried event can run your workflow
  twice, so make steps safe to repeat where it matters.
- **Rate limits.** 600 reads and 120 changes a minute per key by default; over that, `429` with
  `Retry-After`.
- **Task use.** Each event that reaches the workflow runs its action steps, which count as tasks.
  Tick only the events you use.

## Troubleshooting

**Pabbly captured a request with only `message` and `webhook_id`.** That is the test `ping`.
Capture again and make a real card change.

**401 `INVALID_KEY`.** The key is mistyped, expired, revoked or switched off. REST keys start with
`nbk_`; an MCP key (`nbm_`) is refused.

**401 although the key is right.** Your web server may remove the `Authorization` header. Add a
header `X-NextBoards-Token` with the bare key instead.

**403 `INSUFFICIENT_SCOPE`.** The key lacks the permission named in `meta.required_scope`.

**Nothing arrives.** Check that the webhook is switched on, has the event ticked and covers the
board. The **Deliveries** tab shows what Pabbly answered.

## See also

- [Setting up webhooks](../webhooks/setup.md)
- [Payload data](../webhooks/payload.md)
- [Getting started with the REST API](../rest-api/getting-started.md)
- [Zapier integration](zapier.md), [Make integration](make.md), [n8n integration](n8n.md),
  [Pipedream integration](pipedream.md)
