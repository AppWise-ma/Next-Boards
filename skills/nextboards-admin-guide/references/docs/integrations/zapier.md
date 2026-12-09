# Zapier integration

Connect Zapier to Next Boards, the Kanban board for Joomla, to pass work between your boards and
thousands of other apps. Next Boards sends board events (a card created, moved or completed) to a
Zap, and a Zap can create, move or comment on cards through the Next Boards REST API.

Next Boards has no app of its own in the Zapier directory. You connect it with Zapier's own
building blocks: **Webhooks by Zapier** to receive events, and the same app's **Custom Request**
action to call the REST API.

## What you can do

- **New card → spreadsheet row.** Each card created on a board adds a row to Google Sheets or
  Excel, with its title, list and due date.
- **Form entry → new card.** A form, a CRM deal or a help desk ticket creates a card in the right
  list.
- **Card completed → e-mail.** When a card is marked complete, send the client a short e-mail or
  post a message in a chat channel.

## Before you start

- In Next Boards, open **Configuration → Apps** and switch on **Webhooks** (to send events) and
  **REST API** (to change cards). Both are off on a new site.
- To add webhooks you need to be a Super User or hold the site permission **Add webhooks** (under
  **Webhooks** in **Configuration → Site permissions**).
- A Zapier account on a plan that includes Webhooks by Zapier. It is a premium app and is not
  available on Zapier's Free plan.

## Send new cards to Zapier

1. In Zapier, create a Zap. For the trigger, choose **Webhooks by Zapier** and the event
   **Catch Hook**. Copy the webhook address Zapier shows.
2. In Next Boards, open **Configuration → Webhooks** and click **Add webhook**.
3. Paste the Zapier address into **Address**. Give it a **Name**, for example "Zapier: new cards".
4. Under **Events to send**, tick only what the Zap uses, for example **A card is created**.
5. Under **Which boards**, choose **Every board I can open**, **The boards of some workspaces** or
   **Some boards**. Click **Add webhook**, copy the signing secret and click **I have copied it**.
6. Click **Send test** next to the webhook. Zapier receives a `ping` event. To get a sample with
   card fields, create a test card on a board the webhook covers.
7. In Zapier, test the trigger and pick that sample. Map the fields in your action step:

| What you want | Field in the payload |
|---|---|
| The event | `type`, for example `card.created` |
| Card title | `data.card.title` |
| Card description | `data.card.description` |
| Due date | `data.card.due` |
| Link to the card | `data.card.url` |
| Who did it | `data.actor.name` |
| List it moved to | `data.details.to_stage_title` (on `card.moved`) |

8. Add a filter step on `type` if the webhook sends more than one event, then turn the Zap on.

Every field is listed in [Payload data](../webhooks/payload.md).

## Create cards from Zapier

1. In Next Boards, open **Configuration → REST API**, click **New key**, name it "Zapier" and use
   the **Quick choice** **Work on cards** (it gives `cards:write`, `comments:write` and more). Click
   **Make key** and copy the key: it is shown once.
2. Find the ids you need with `GET /boards/{id}`: it returns the board's `lists`, `labels` and
   `members`.
3. In your Zap, add an action **Webhooks by Zapier** with the event **Custom Request**.
4. Set the method to `POST` and the URL to
   `https://www.example.com/api/index.php/v1/nextboards/cards`.
5. Add the headers `Authorization: Bearer nbk_your_key` and `Content-Type: application/json`.
6. Type the JSON body in the data field, with values mapped from earlier steps:

```json
{
  "board_id": 12,
  "list_id": 40,
  "title": "New lead: Acme Ltd",
  "description": "Sent from the contact form.",
  "due": "2026-12-01",
  "priority": "high"
}
```

The answer is `201 Created` with the new card in `data`.

Other useful calls:

- Move a card: `POST /cards/{id}/move` with `{"list_id": 43}`.
- Mark it complete: `POST /cards/{id}/complete`.
- Comment on it: `POST /cards/{id}/comments` with `{"body": "Paid in full."}` (needs
  `comments:write` and the Comments app).

See [Endpoint details](../rest-api/endpoint-details.md) for every field.

## Good to know

- **Signatures.** Each request carries `webhook-id`, `webhook-timestamp` and `webhook-signature`.
  Zapier can skip the check. Catch Hook does not pass request headers on; Zapier's **Catch Raw
  Hook** does, if you want to check the signature yourself. See
  [Verifying signatures](../webhooks/signatures.md).
- **Retries.** If Zapier does not answer with a 2xx within 5 seconds, Next Boards tries again, up to
  8 times over about two days. A retry has the same `webhook-id`, so a Zap that stores ids can skip
  repeats.
- **Rate limits.** Each key can make 600 reads and 120 changes a minute by default. Over that, the
  answer is `429` with `Retry-After`.
- **Zapier limits.** Each run counts against your Zapier plan's task allowance. Tick only the events
  you use.

## Troubleshooting

**The test arrives but there is nothing to map.** **Send test** sends a `ping` with no card. Create
or move a card on a covered board, then load that sample in Zapier.

**401 `INVALID_KEY`.** The key is mistyped, revoked, expired or switched off, or it is an MCP key
(`nbm_`). REST keys start with `nbk_`.

**403 `INSUFFICIENT_SCOPE`.** The key lacks the permission named in `meta.required_scope`. Edit the
key and tick it.

**Every key is refused with 401.** Your web server may drop the `Authorization` header. Send the
key in an `X-NextBoards-Token` header instead. The REST API **Health** tab checks this.

**Nothing arrives in Zapier.** Check that the webhook is switched on, the event is ticked and the
board is covered. The **Deliveries** tab shows what Zapier answered.

## See also

- [Setting up webhooks](../webhooks/setup.md)
- [Payload data](../webhooks/payload.md)
- [Getting started with the REST API](../rest-api/getting-started.md)
- [Make integration](make.md), [n8n integration](n8n.md), [Pipedream integration](pipedream.md),
  [Pabbly Connect integration](pabbly-connect.md)
