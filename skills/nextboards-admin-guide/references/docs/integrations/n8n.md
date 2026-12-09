# n8n integration

Connect n8n to Next Boards, the Kanban board for Joomla, to automate your boards with workflows
you can host yourself. Next Boards sends board events to an n8n workflow as they happen, and the
workflow can create, move or comment on cards through the Next Boards REST API.

Next Boards has no dedicated n8n node. You use two core nodes: the **Webhook** node to receive
events, and the **HTTP Request** node to call the REST API.

## What you can do

- **Card completed → client e-mail.** Send the client a short e-mail when their card is marked
  complete.
- **Support ticket → card.** A help desk ticket creates a card in the "To do" list.
- **Card assigned → chat message.** Tell someone in a chat channel that a card is now theirs.
- **AI summary as a comment.** Pass a new card's description to an AI model in n8n and post the
  answer back as a comment.

## Before you start

- In Next Boards, open **Configuration → Apps** and switch on **Webhooks** and **REST API**. Both
  are off on a new site.
- You need to be a Super User or hold the site permission **Add webhooks** (under **Webhooks** in
  **Configuration → Site permissions**).
- An n8n instance, on n8n Cloud or self-hosted. It must be reachable from your Joomla server.

## Send board events to n8n

1. In n8n, create a workflow and add a **Webhook** node. Set **HTTP Method** to `POST`.
2. The node has a **Test URL** and a **Production URL**. Copy the **Test URL** while you build.
3. In Next Boards, open **Configuration → Webhooks** and click **Add webhook**. Paste the address
   into **Address** and give it a **Name**, for example "n8n: completed cards".
4. Under **Events to send**, tick for example **A card is marked complete**. Choose **Which
   boards**, click **Add webhook**, copy the signing secret and click **I have copied it**.
5. In n8n, click **Listen for Test Event**, then complete a card on a covered board. The request
   shows up in the editor.
6. Use the fields in the next nodes. The JSON body is under `body`:

| What you want | Expression |
|---|---|
| The event | `{{ $json.body.type }}` |
| Card title | `{{ $json.body.data.card.title }}` |
| Card link | `{{ $json.body.data.card.url }}` |
| Board id | `{{ $json.body.data.board_id }}` |
| Who did it | `{{ $json.body.data.actor.name }}` |
| Event id (for duplicates) | `{{ $json.body.id }}` |

7. When the workflow works, edit the webhook in Next Boards and replace the address with the
   **Production URL**. Then publish (activate) the workflow. The test address only listens while
   you test in the editor.

Keep **Respond** on **Immediately** so n8n answers within the 5 seconds Next Boards waits for.

## Create or update cards from n8n

1. In Next Boards, open **Configuration → REST API**, click **New key**, name it "n8n" and use the
   **Quick choice** **Work on cards**. Click **Make key** and copy the key.
2. In n8n, create a credential of type **Header Auth**: name `Authorization`, value
   `Bearer nbk_your_key`. The credential keeps the key out of the workflow itself.
3. Add an **HTTP Request** node. Method `POST`, URL
   `https://www.example.com/api/index.php/v1/nextboards/cards`, authentication through that
   credential, and a JSON body:

```json
{
  "board_id": 12,
  "list_id": 40,
  "title": "{{ $json.subject }}",
  "description": "{{ $json.text }}",
  "position": "top"
}
```

4. To move a card, call `POST /cards/{id}/move` with `{"list_id": 43}`. To comment, call
   `POST /cards/{id}/comments` with `{"body": "..."}`. To change fields, `PATCH /cards/{id}` with
   only the fields that change.

The answer's `data` holds the card in the same shape the webhooks send.

## Good to know

- **Signatures.** To check them in n8n, switch on the Webhook node's **Raw Body** option so you get
  the body exactly as it arrived, then compute the HMAC in a Code node as shown in
  [Verifying signatures](../webhooks/signatures.md). Headers are in `headers`, for example
  `webhook-signature`.
- **Self-hosted on your own network.** Next Boards refuses addresses on the server itself or on a
  private network. A Super User can allow them under **Allow addresses on this server or the local
  network** in the Webhooks **Settings**. Leave it off unless n8n really lives there.
- **Duplicates and order.** A retry carries the same `id`. Compare `data.card.updated_at` before
  overwriting your copy.
- **Rate limits.** 600 reads and 120 changes a minute per key by default; over that, `429` with
  `Retry-After`.

## Troubleshooting

**It works in the editor but not once published.** Next Boards still sends to the **Test URL**.
Edit the webhook and paste the **Production URL**.

**"The address points to a private or reserved network address".** Your n8n runs on a local or
private address. Use a public address, or ask a Super User to allow local addresses.

**401 `INVALID_KEY`.** Check the credential's value is `Bearer ` followed by the `nbk_` key. If the
key is right, your server may drop the `Authorization` header: use `X-NextBoards-Token` as the
header name instead, with the bare key as the value.

**403 `INSUFFICIENT_SCOPE`.** The key lacks the permission named in `meta.required_scope`.

**Deliveries stay "Waiting".** Open the Webhooks **Health** tab: the retry task or the task plugin
may be off.

## See also

- [Setting up webhooks](../webhooks/setup.md)
- [Verifying signatures](../webhooks/signatures.md)
- [Getting started with the REST API](../rest-api/getting-started.md)
- [Zapier integration](zapier.md), [Make integration](make.md), [Pipedream integration](pipedream.md),
  [Pabbly Connect integration](pabbly-connect.md)
