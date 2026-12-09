# Make integration

Connect Make (formerly Integromat) to Next Boards, the Kanban board for Joomla, to build visual
scenarios around your boards. Next Boards sends board events to a Make scenario the moment they
happen, and a scenario can create, move or comment on cards through the Next Boards REST API.

Next Boards has no app of its own in Make. You use Make's general modules: the **Webhooks** app's
**Custom webhook** trigger to receive events, and the **HTTP** app's **Make a request** module to
call the REST API.

## What you can do

- **Card moved to "Done" → invoice draft.** When a card reaches a list, create a draft in your
  accounting tool.
- **New order → new card.** A shop order or a form entry becomes a card with a due date.
- **Card completed → message.** Post a note in Slack or Microsoft Teams when work is finished.
- **Overdue work → report.** Collect `card.due_changed` events in a spreadsheet.

## Before you start

- In Next Boards, open **Configuration → Apps** and switch on **Webhooks** and **REST API**. Both
  are off on a new site.
- You need to be a Super User or hold the site permission **Add webhooks** (under **Webhooks** in
  **Configuration → Site permissions**).
- A Make account. The Free plan includes 1,000 credits a month; each module run uses credits.

## Send board events to Make

1. In Make, create a scenario and add the **Webhooks** app's **Custom webhook** module. Add a
   webhook and copy its address.
2. In Next Boards, open **Configuration → Webhooks** and click **Add webhook**.
3. Paste the address into **Address** and give it a **Name**, for example "Make: done cards".
4. Under **Events to send**, tick what the scenario needs, for example **A card moves to another
   list or board**.
5. Choose **Which boards**, click **Add webhook**, copy the signing secret and click **I have
   copied it**.
6. In Make, let the Custom webhook module wait for data, then create or move a card on a covered
   board. Make learns the structure from that request. **Send test** works too, but its `ping` has
   no card fields.
7. Map the fields in the next modules:

| What you want | Field in the payload |
|---|---|
| The event | `type` |
| Card id and title | `data.card.id`, `data.card.title` |
| List the card is in | `data.card.list_id` |
| Lists before and after a move | `data.details.from_stage_title`, `data.details.to_stage_title` |
| Labels and assignees | `data.card.labels`, `data.card.assignees` |
| Link to the card | `data.card.url` |

8. Add a filter after the trigger, for example `type` equals `card.moved` and
   `data.details.to_stage_title` equals `Done`. Turn the scenario on.

Make answers `200 Accepted` as soon as a request is queued, well within the 5 seconds Next Boards
waits for.

## Create cards from Make

1. In Next Boards, open **Configuration → REST API**, click **New key**, name it "Make" and pick
   the **Quick choice** **Work on cards**. Click **Make key** and copy the key.
2. Read `GET /boards/{id}` once to find the `lists` ids and `labels` ids you need.
3. In Make, add the **HTTP** app's **Make a request** module.
4. Set the URL to `https://www.example.com/api/index.php/v1/nextboards/cards` and the method to
   `POST`.
5. Add a header `Authorization` with the value `Bearer nbk_your_key`.
6. Send a JSON body:

```json
{
  "board_id": 12,
  "list_id": 40,
  "title": "Order 1042: print 500 flyers",
  "due": "2026-12-01",
  "label_ids": [3],
  "assignee_ids": [42]
}
```

The answer is `201 Created` with the card in `data`. Keep `data.id` if a later module must move
or comment on it:

```http
POST /api/index.php/v1/nextboards/cards/345/comments
Authorization: Bearer nbk_your_key
Content-Type: application/json

{"body": "Proof approved by the client."}
```

To retry a create safely, add an `Idempotency-Key` header with a value unique to that order. See
[Worked example & advice](../rest-api/best-practices.md).

## Good to know

- **Signatures.** Requests are signed in the Standard Webhooks format. Make can skip the check.
  See [Verifying signatures](../webhooks/signatures.md).
- **Duplicates.** Retries keep the same `webhook-id` and the same body. Store the top-level `id`
  in a data store and skip ids you have already seen if a repeat would do harm.
- **Retries.** Without a 2xx within 5 seconds, Next Boards tries again after 1 minute, 5 minutes,
  and so on, up to 8 tries over about two days.
- **Rate limits.** 600 reads and 120 changes a minute per key by default.
- **Make limits.** Every webhook request uses credits, so tick only the events you use. Make keeps
  each webhook's requests in a queue whose size depends on your plan.

## Troubleshooting

**Make shows only `message` and `webhook_id`.** That is the `ping` from **Send test**. Redetermine
the data structure with a real card event.

**401 `INVALID_KEY`.** Check the key starts with `nbk_`, is switched on and has not expired.

**403 `INSUFFICIENT_SCOPE` or `APP_DISABLED`.** The key lacks a permission, or the app behind the
endpoint (for example Comments) is off. `meta` names which.

**401 on every call although the key is right.** The web server drops `Authorization`. Send the
key in `X-NextBoards-Token` instead.

**422 `VALIDATION_FAILED`.** A field is unknown or wrong. `source.pointer` names it.

## See also

- [Setting up webhooks](../webhooks/setup.md)
- [Payload data](../webhooks/payload.md)
- [Getting started with the REST API](../rest-api/getting-started.md)
- [Zapier integration](zapier.md), [n8n integration](n8n.md), [Pipedream integration](pipedream.md),
  [Pabbly Connect integration](pabbly-connect.md)
