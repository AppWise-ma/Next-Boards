# Webhooks

Webhooks send what happens on your boards to another service the moment it happens: a card is created, moved or completed, a comment is written, a client approves a review. Use them with Zapier, Make, n8n or your own code, for example to post new cards in a chat channel, update a spreadsheet or start a job in another tool.

Webhooks is an app of its own: switch it on in **Configuration → Apps** (it is off on a new site). It works without the other apps. Its events for comments, checklists, attachments and client reviews are sent while their app is on.

---

## Who can add webhooks

Each webhook belongs to the person who adds it. A Super User can always add them. Others need the site permission **Add webhooks** (under **Webhooks** in **Configuration → Site permissions**), which is offered while the app is on. A person can have up to 20 webhooks.

A webhook only sends events of boards its owner can open. If the owner loses access to a board, its events stop. A personal Inbox never sends events.

## Add a webhook

1. Open **Configuration → Webhooks** and click **Add webhook**.
2. **Address**: the address the other service gave you, for example a Zapier "Catch Hook" address. Next Boards sends a POST with JSON to it for each event.
3. **Name**: what receives it, for example "Zapier: new cards". Left empty, the address's host is used.
4. **Events to send**: tick the events you want, grouped by Boards, Lists, Cards, Comments, Checklists, Attachments and Client review.
5. **Which boards**: **Every board I can open**, **The boards of some workspaces** or **Some boards**.
6. Click **Add webhook**.

The **signing secret** is shown next. Copy it and give it to the receiver, then click **I have copied it**: the receiver uses it to check that each request really comes from your site. You can show it again later from the webhook's menu.

### Events

| Group | Events |
| --- | --- |
| Boards | A board is created, renamed, moved or its visibility changes, archived, restored; someone joins or leaves a board |
| Lists | A list is added, renamed, archived, restored, deleted |
| Cards | A card is created, changed, moved to another list or board, marked complete or not complete, archived, restored, deleted; someone is assigned to or taken off a card; a due date is set, changed or removed; a custom field value changes |
| Comments | A comment is written, edited, deleted |
| Checklists | A checklist item is ticked or unticked |
| Attachments | A file is attached or deleted |
| Client review | A client approves a review or asks for changes |

Changes made in Next Boards, by an automation, through the [REST API](../configuration/rest-api.md) or by an AI assistant through the [MCP Server](../configuration/mcp-server.md) all send events. Cards imported from a CSV file do not.

## Manage your webhooks

The **Webhooks** tab lists your webhooks with their events, their boards, what is waiting and what failed, and when one was last delivered.

- **Send test** sends a `ping` event at once and shows what the receiver answered.
- The switch next to it stops a webhook for a while: nothing is sent, and what waits for a retry is cancelled. Switch it on again to go on.

The **…** menu of a webhook has:

- **Edit**: change the address, name, events or boards.
- **Deliveries**: its delivery log.
- **Show signing secret** and **New signing secret**. A new secret is used at once, so give it to the receiver straight away or it will refuse the requests.
- **Delete**: the webhook stops at once, with its delivery log. Automations that send to it skip that step.

## Deliveries and retries

The **Deliveries** tab lists every request sent, newest first, with what the receiver answered. **Details** shows the body that was sent.

- An answer with any 2xx status within 5 seconds counts as delivered.
- Anything else, or no answer, is tried again after 1 minute, 5 minutes, 30 minutes, 2 hours, 6 hours, 12 hours and 24 hours. After 8 tries (about two days) it counts as **Failed**.
- An answer of `410 Gone` stops it at once: the receiver has retired that address.
- **Send again** sends a delivery once more right away.
- **Clear log** removes the finished deliveries. Those still waiting for a retry stay.

Retries are sent by the scheduled task "NextBoards - webhooks", which runs every minute. It is made when you save your first webhook. While the Webhooks app is switched off, nothing is sent and waiting deliveries are held until it is switched back on.

## Send a webhook from an automation

An automation can send a card to one of your webhooks: add the action **Send a webhook** and choose the webhook. It sends the event `automation.triggered` with the card, only to that webhook, whatever events it is set to. See [Automation](../features/automation.md).

## What a request looks like

Each event is one POST with a JSON body:

```json
{
  "id": "msg_2f7c1d9e8a0b4c6d5e3f1a2b9c8d7e6f",
  "type": "card.created",
  "timestamp": "2026-11-20T14:05:00Z",
  "data": {
    "board_id": 12,
    "card_id": 345,
    "actor": { "id": 42, "name": "Emma Clarke" },
    "via": "app",
    "card": { "id": 345, "number": 87, "board_id": 12, "list_id": 40, "title": "Call the printer", "url": "https://www.example.com/...", "...": "..." },
    "details": {}
  }
}
```

- `type` is the event, for example `card.moved` or `comment.created`.
- `data.card` (or `data.board`, `data.list`) is the same shape the REST API answers, so the OpenAPI file describes it. A comment, checklist item or attachment event adds `comment`, `checklist_item` or `attachment`.
- `data.via` says where the change came from: `app`, `api` or `mcp`.
- Times are in UTC.

The request carries these headers:

| Header | |
| --- | --- |
| `webhook-id` | The event's id. The same event sent to several webhooks, and every retry, keeps it: use it to skip a duplicate. |
| `webhook-timestamp` | When this try was sent (Unix seconds). |
| `webhook-signature` | `v1,` followed by the signature. |
| `X-NextBoards-Event` | The event, as in `type`. |

### Check the signature

The signature follows the [Standard Webhooks](https://www.standardwebhooks.com/) format, so their libraries can check it. Tools such as Zapier can skip the check; your own code should do it. The signature is an HMAC-SHA256, in base64, of `webhook-id.webhook-timestamp.body`, made with the secret without its `whsec_` start, base64-decoded. In Node.js:

```js
import { createHmac, timingSafeEqual } from 'node:crypto';

function verify(secret, headers, rawBody) {
  const key = Buffer.from(secret.replace(/^whsec_/, ''), 'base64');
  const signed = `${headers['webhook-id']}.${headers['webhook-timestamp']}.${rawBody}`;
  const expected = 'v1,' + createHmac('sha256', key).update(signed).digest('base64');
  const given = String(headers['webhook-signature'] ?? '').split(' ');
  return given.some((s) => s.length === expected.length && timingSafeEqual(Buffer.from(s), Buffer.from(expected)));
}
```

Check the body exactly as it arrived, before any JSON parsing. The **Usage** tab shows the same example.

## Manage webhooks through the REST API

A REST API key with the permission `webhooks:manage` can list, add, change, delete and test its owner's webhooks at `/webhooks`, `/webhooks/{id}` and `/webhooks/{id}/test`. See [REST API](../configuration/rest-api.md).

## For Super Users

- **Show everyone's** on the **Webhooks** and **Deliveries** tabs lists the webhooks of every person on the site. You can test, edit, switch off and delete any of them and give one a new signing secret, but only a webhook's owner can see its secret.
- **Settings**:
  - **Allow addresses on this server or the local network**: off by default. Webhooks are only sent to addresses on the internet; otherwise anyone who may add a webhook could make the site call services that are not public.
  - **Keep the delivery log (days)**: 30 by default, from 1 to 365.
- **Health** checks what delivery needs: the "Task - Next Boards" plugin is enabled, the "NextBoards - webhooks" task runs, the queue is moving, and every signing secret has been copied.

## Troubleshooting

**"The address points to a private or reserved network address".** The address is on your own server or local network. Use a public address, or ask a Super User to allow such addresses in **Settings**.

**Nothing arrives.** Click **Send test** on the webhook and read the answer. Check that the webhook is switched on, has the event ticked and covers the board, and that you can open that board yourself.

**Deliveries stay "Waiting".** The **Health** tab tells you why: the "Task - Next Boards" plugin or the "NextBoards - webhooks" scheduled task may be off, or the Webhooks app is switched off.

**The receiver refuses the signature.** The secret was renewed, or the body was changed before the check (parsed and printed again). Give the receiver the current secret from **Show signing secret**, and check the raw body.

**The same event arrives twice.** A retry after a slow answer can repeat a delivery. Skip events whose `webhook-id` you have already handled.
