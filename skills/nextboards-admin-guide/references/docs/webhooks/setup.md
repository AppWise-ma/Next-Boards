# Setting up webhooks

Webhooks send what happens on your boards to another service the moment it happens: a card is
created, moved or completed, a comment is written, a client approves a review. Use them with Zapier,
Make, n8n or your own code, for example to post new cards in a chat channel, update a spreadsheet or
start a job in another tool.

Each event is one HTTP POST with a JSON body, signed with the webhook's own secret and retried until
the receiver has it.

**It is off by default.** Webhooks is an app of its own: switch it on in **Configuration → Apps**
(it is off on a new site). It works without the other apps. Its events for comments, checklists,
attachments and client reviews are sent while their app is on.

Configure them under **Configuration → Webhooks**.

---

## Who can add webhooks

Each webhook belongs to the person who adds it. A Super User can always add them. Others need the
site permission **Add webhooks** (under **Webhooks** in **Configuration → Site permissions**), which
is offered while the app is on. A person can have up to 20 webhooks.

A webhook only sends events of boards its owner can open. If the owner loses access to a board, its
events stop. If the owner's Joomla account is blocked, nothing is sent until it is unblocked. A
personal Inbox never sends events.

---

## Add a webhook

1. Open **Configuration → Webhooks** and click **Add webhook**.
2. **Address**: the address the other service gave you, for example a Zapier "Catch Hook" address.
   Next Boards sends a POST with JSON to it for each event.
3. **Name**: what receives it, for example "Zapier: new cards". Left empty, the address's host is
   used.
4. **Events to send**: tick the events you want, grouped by Boards, Lists, Cards, Comments,
   Checklists, Attachments and Client review. See [Choosing events](#choosing-events).
5. **Which boards**: **Every board I can open**, **The boards of some workspaces** or **Some boards**.
6. Click **Add webhook**.

The **signing secret** is shown next. Copy it and give it to the receiver, then click **I have
copied it**: the receiver uses it to check that each request really comes from your site. You can
show it again later from the webhook's menu. See [Verifying signatures](signatures.md).

Saving a webhook also makes the scheduled task that sends retries, if it does not exist yet (see
[The retry task](#the-retry-task)).

---

## Choosing events

Events are grouped as on the screen: **Boards**, **Lists**, **Cards**, **Comments**, **Checklists**,
**Attachments** and **Client review**. The full list, with what each carries, is in
[Payload data](payload.md).

Tick only the events the receiving system uses. A webhook needs at least one event.

Changes made in Next Boards, by an automation, through the [REST API](../rest-api/getting-started.md)
or by an AI assistant through the [MCP Server](../configuration/mcp-server.md) all send events. Cards
imported from a CSV file do not.

---

## Manage your webhooks

The **Webhooks** tab lists your webhooks with their events, their boards, what is waiting and what
failed, and when one was last delivered.

- **Send test** sends a `ping` event at once and shows what the receiver answered. It is not logged
  as a delivery.
- The switch next to it stops a webhook for a while: nothing is sent, and what waits for a retry is
  cancelled. Switch it on again to go on.

The **…** menu of a webhook has:

- **Edit**: change the address, name, events or boards.
- **Deliveries**: its delivery log.
- **Show signing secret** and **New signing secret**. A new secret is used at once, so give it to
  the receiver straight away or it will refuse the requests.
- **Delete**: the webhook stops at once, with its delivery log. Automations that send to it skip
  that step.

The **Usage** tab shows what a request looks like and how to check its signature.

---

## The delivery queue

Every event is first **queued**, then sent:

1. **The first attempt** is made as soon as the request that caused the event has finished. On
   PHP-FPM the person's page has already been sent by then, so a slow receiver never slows down
   Next Boards.
2. **The receiver must answer with any 2xx status within 5 seconds.** That counts as delivered.
3. **Anything else, or no answer, is tried again** after 1 minute, 5 minutes, 30 minutes, 2 hours,
   6 hours, 12 hours and 24 hours. After 8 tries (about two days) it counts as **Failed**.
4. **An answer of `410 Gone` stops it at once**: the receiver has retired that address.

Every retry carries the **same `webhook-id` and the same body** as the first attempt: to the receiver
it is the same event, delivered again. Only `webhook-timestamp` and the signature are new. See
[Verifying signatures](signatures.md).

An event is only sent once the change that caused it is saved. A change that fails and is undone
sends nothing.

**A receiver that cannot be reached at all** (no connection, a name that does not resolve) is not
tried again in the same run: its other deliveries wait for the next run.

**While the Webhooks app is switched off**, nothing is queued or sent, and waiting deliveries are
held, without using up their tries, until it is switched back on.

Events are delivered **at least once**, and a retry can arrive after a later event about the same
card. Skip events whose `webhook-id` you have already handled, and compare `updated_at` in the data
before overwriting your copy of a record.

---

## The retry task

Retries are sent by the scheduled task **NextBoards - webhooks**, which runs every minute, through
the **Task - Next Boards** plugin. The task is made when you save a webhook, if it does not exist
yet. Without it, a delivery that fails the first time is never retried.

The same task removes old rows from the delivery log, about once an hour.

Joomla runs scheduled tasks when someone visits the site, unless a cron job runs them. On a quiet
site, retries can be late. See [Scheduled tasks](../configuration/scheduled-tasks.md).

---

## Delivery log

The **Deliveries** tab lists every request sent, newest first, with what the receiver answered.
**Details** shows the body that was sent.

| Status | Meaning |
|---|---|
| **Waiting** | Not sent yet, or an attempt failed and the next one is planned |
| **Delivered** | The receiver answered 2xx |
| **Failed** | 8 tries failed, or the receiver answered `410 Gone` |
| **Cancelled** | The webhook was switched off before the delivery could be sent |

- **Send again** sends a delivery once more right away, whatever state it ended in. It is the same
  event with the same `webhook-id`, so a receiver that skips duplicates does not handle it twice.
- **Clear log** removes the finished deliveries. Those still waiting for a retry stay.

Finished deliveries are kept for 30 days unless a Super User changes it (see below).

---

## Choosing endpoints

- **The address must be on the internet.** A webhook is a request your server makes, so Next Boards
  refuses addresses on the server itself or on a private or reserved network, addresses with a user
  name or password in them, and hosts that cannot be found. Only `http://` and `https://` addresses
  are taken. This is checked when you save and again on every send; the send goes to the address
  that was checked, and redirects are not followed.
- **Receiving system on your own network?** A Super User can switch on **Allow addresses on this
  server or the local network** in **Settings**. Leave it off otherwise.
- **Use HTTPS.** Payloads carry card titles, comments and names.
- **Answer quickly.** Reply with a 2xx as soon as the request is checked and stored, and do the slow
  work afterwards; an answer that takes more than 5 seconds counts as a failure and is retried.

---

## Send a webhook from an automation

An automation can send a card to one of your webhooks: add the action **Send a webhook** and choose
the webhook. It sends the event `automation.triggered` with the card, only to that webhook, whatever
events it is set to. See [Automation](../features/automation.md) and
[Payload data](payload.md#automation).

---

## Manage webhooks through the REST API

A REST API key with the permission `webhooks:manage` can list, add, change, delete and test its
owner's webhooks at `/webhooks`, `/webhooks/{id}` and `/webhooks/{id}/test`. See
[Endpoint details](../rest-api/endpoint-details.md#webhooks).

---

## For Super Users

- **Show everyone's** on the **Webhooks** and **Deliveries** tabs lists the webhooks of every person
  on the site. You can test, edit, switch off and delete any of them and give one a new signing
  secret, but only a webhook's owner can see its secret.
- **Settings**:
  - **Allow addresses on this server or the local network**: off by default. Webhooks are only sent
    to addresses on the internet; otherwise anyone who may add a webhook could make the site call
    services that are not public.
  - **Keep the delivery log (days)**: 30 by default, from 1 to 365.
- **Health** checks what delivery needs: the "Task - Next Boards" plugin is enabled, the
  "NextBoards - webhooks" task runs, the queue is moving, and every signing secret has been copied.

---

## Webhooks versus the API

They solve different problems and are usually used together:

| Use | Reach for |
|---|---|
| "Tell me when a card is created" | Webhooks |
| "Give me the cards of this board" | [REST API](../rest-api/getting-started.md) |
| "Create a card from my form" | REST API |
| "Keep my system in sync" | Webhooks to learn of changes, the API's `updated_since` lists to catch up after downtime |

Each event's `data` carries the card, board or list in the same shape the REST API returns, so you
can usually act on the webhook alone.

---

## Troubleshooting

**"The address points to a private or reserved network address".** The address is on your own
server or local network. Use a public address, or ask a Super User to allow such addresses in
**Settings**.

**Nothing arrives.** Click **Send test** on the webhook and read the answer. Check that the webhook
is switched on, has the event ticked and covers the board, and that you can open that board
yourself.

**Deliveries stay "Waiting".** The **Health** tab tells you why: the "Task - Next Boards" plugin or
the "NextBoards - webhooks" scheduled task may be off, or the Webhooks app is switched off.

**The receiver refuses the signature.** The secret was renewed, or the body was changed before the
check (parsed and printed again). Give the receiver the current secret from **Show signing secret**,
and check the raw body. See [Verifying signatures](signatures.md).

**The same event arrives twice.** A retry after a slow answer can repeat a delivery. Skip events
whose `webhook-id` you have already handled.

---

## See also

- [Payload data](payload.md): every event and what it carries
- [Verifying signatures](signatures.md)
- [REST API](../rest-api/getting-started.md): the API to read and change boards
- [App Manager](../configuration/app-manager.md): switching the Webhooks app on
