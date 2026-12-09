# Pipedream integration

Connect Pipedream to Next Boards, the Kanban board for Joomla, when you want automations with a
bit of code in them. Next Boards sends board events to a Pipedream workflow as they happen, and the
workflow can create, move or comment on cards through the Next Boards REST API.

Next Boards has no app of its own in Pipedream. You use the **HTTP / Webhook** trigger to receive
events, and either the **Send HTTP Request** action or a Node.js code step to call the REST API.

## What you can do

- **Card events → your database.** Keep a copy of your cards in your own database or data
  warehouse, updated on every change.
- **GitHub issue → card.** A new issue in another service creates a card with a link back.
- **Card moved → status update.** When a card reaches "Done", update the matching record in your
  CRM.
- **Checked signatures.** Pipedream's code steps make it easy to verify every request before acting
  on it.

## Before you start

- In Next Boards, open **Configuration → Apps** and switch on **Webhooks** and **REST API**. Both
  are off on a new site.
- You need to be a Super User or hold the site permission **Add webhooks** (under **Webhooks** in
  **Configuration → Site permissions**).
- A Pipedream account. Check Pipedream's pricing page for what your plan allows to run in
  production.

## Send board events to Pipedream

1. In Pipedream, create a workflow, click **Add Trigger** and choose **HTTP / Webhook**. Copy the
   endpoint address it creates.
2. In Next Boards, open **Configuration → Webhooks** and click **Add webhook**.
3. Paste the address into **Address** and give it a **Name**, for example "Pipedream: card sync".
4. Under **Events to send**, tick the events you need, for example **A card is created**, **A card
   is renamed or its details change** and **A card moves to another list or board**.
5. Choose **Which boards**, click **Add webhook**, copy the signing secret and click **I have
   copied it**.
6. Click **Send test**, then make a change on a covered board so Pipedream has a real card event.
7. In later steps, the request is in `steps.trigger.event`: the JSON body in `body`, the headers
   (lower case) in `headers`.

| What you want | Path |
|---|---|
| The event | `steps.trigger.event.body.type` |
| Event id | `steps.trigger.event.body.id` |
| Card | `steps.trigger.event.body.data.card` |
| Card title | `steps.trigger.event.body.data.card.title` |
| Last change | `steps.trigger.event.body.data.card.updated_at` |
| Signature | `steps.trigger.event.headers["webhook-signature"]` |

8. Deploy the workflow.

By default Pipedream answers `200 OK` at once, which is what Next Boards needs.

## Create or update cards from Pipedream

1. In Next Boards, open **Configuration → REST API**, click **New key**, name it "Pipedream" and
   use the **Quick choice** **Work on cards**. Click **Make key** and copy the key.
2. In Pipedream, store the key as an environment variable, for example `NEXTBOARDS_KEY`, rather
   than in the code.
3. Add a Node.js code step:

```js
export default defineComponent({
  async run({ steps, $ }) {
    const res = await fetch('https://www.example.com/api/index.php/v1/nextboards/cards', {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${process.env.NEXTBOARDS_KEY}`,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        board_id: 12,
        list_id: 40,
        title: 'Fix the login page',
        description: 'Reported in issue 214.',
        priority: 'urgent',
      }),
    });
    if (!res.ok) throw new Error(`Next Boards answered ${res.status}`);
    return (await res.json()).data;
  },
});
```

The answer's `data` is the new card. Use `data.id` for later calls: `POST /cards/{id}/move` with
`{"list_id": 43}`, `POST /cards/{id}/complete`, or `POST /cards/{id}/comments` with
`{"body": "..."}`.

If you prefer no code, the **Send HTTP Request** action takes the same address, headers and body.

## Good to know

- **Signatures.** A Pipedream code step can check the `webhook-signature` header with the Node.js
  example in [Verifying signatures](../webhooks/signatures.md). The check needs the body exactly
  as it arrived: a body that was parsed and printed again fails it. Check how your trigger passes
  the raw body before you rely on it.
- **Duplicates.** Retries and **Send again** keep the same `id`. Save handled ids, for example in a
  Pipedream data store, and skip repeats.
- **Order.** A retry can arrive after a later event about the same card. Compare `updated_at` and
  keep the newer.
- **Rate limits.** 600 reads and 120 changes a minute per key by default; over that, `429` with
  `Retry-After`. To catch up after downtime, list cards with `updated_since` (see
  [Conventions & errors](../rest-api/conventions.md)).

## Troubleshooting

**The signature check always fails.** The secret was renewed, or the body was changed before the
check. Use the current secret from **Show signing secret**, remove its `whsec_` start and
base64-decode it, and sign the raw body.

**401 `INVALID_KEY`.** The key is wrong, expired or switched off, or the environment variable is
empty. If the key is right, your server may drop `Authorization`: send `X-NextBoards-Token:
nbk_your_key` instead.

**403 `INSUFFICIENT_SCOPE`.** Add the permission named in `meta.required_scope` to the key.

**404 on a card that exists.** The key's owner cannot open that board. A key sees only what its
owner can see.

**Deliveries fail with a timeout.** Pipedream must answer within 5 seconds. Do not make the trigger
wait for slow steps before it answers.

## See also

- [Setting up webhooks](../webhooks/setup.md)
- [Verifying signatures](../webhooks/signatures.md)
- [Endpoint details](../rest-api/endpoint-details.md)
- [Zapier integration](zapier.md), [Make integration](make.md), [n8n integration](n8n.md),
  [Pabbly Connect integration](pabbly-connect.md)
