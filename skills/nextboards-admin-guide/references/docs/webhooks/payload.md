# Payload data

## The payload

Each event is one POST with a JSON body of this shape:

```json
{
  "id": "msg_2f7c1d9e8a0b4c6d5e3f1a2b9c8d7e6f",
  "type": "card.created",
  "timestamp": "2026-11-20T14:05:00Z",
  "data": { }
}
```

| Field | Meaning |
|---|---|
| `id` | The event's id. The same value as the `webhook-id` header, on every webhook that receives the event and on every retry. Use it to skip a duplicate |
| `type` | The event, from the tables below, for example `card.moved` |
| `timestamp` | When the event was queued, ISO 8601 in UTC |
| `data` | Where it happened, who did it and the object it is about; see below |

The body is the same, byte for byte, on every retry.

### What `data` contains

Every event's `data` has:

| Field | Meaning |
|---|---|
| `board_id` | The board it happened on |
| `card_id` | The card it is about, or `null` for a board or list event |
| `actor` | Who made the change: `{ "id", "name" }`, or `null` |
| `via` | Where the change came from: `app` (Next Boards itself), `api` (the [REST API](../rest-api/getting-started.md)) or `mcp` (an AI assistant through the [MCP Server](../configuration/mcp-server.md)). `automation` on `automation.triggered` |
| `details` | Details of the change, for example `from_stage`, `to_stage`, `from_stage_title` and `to_stage_title` when a card moves between lists. Its keys depend on the event |

Plus the object the event is about, **in the same shape the REST API returns it** (the OpenAPI file
describes it, see [Endpoint details](../rest-api/endpoint-details.md)):

| Events | Adds |
|---|---|
| `board.*` | `board`: the board |
| `list.*` | `list`: the list |
| `card.*`, `review.*`, `automation.triggered` | `card`: the card |
| `comment.*` | `card` and `comment` |
| `checklist_item.*` | `card` and `checklist_item` |
| `attachment.*` | `card` and `attachment` |

The object is read right after the change is saved, so it shows the state after the change. It is
`null` when it no longer exists, for example after `card.deleted`, `list.deleted`,
`comment.deleted` or `attachment.deleted`.

**Two different `id`s.** `data.card.id` (or `data.card_id`) is the card, the key to join on. The
top-level `id` identifies the *event*.

---

## Events

Thirty-two events in seven groups, plus `automation.triggered` and `ping`.

### Boards

| Event | When |
|---|---|
| `board.created` | A board is created |
| `board.updated` | A board is renamed, moved to another workspace or its visibility changes |
| `board.archived` | A board is archived |
| `board.restored` | A board is restored |
| `board.member_added` | Someone joins a board, or is added to it |
| `board.member_removed` | Someone leaves a board, or is removed from it |

### Lists

| Event | When |
|---|---|
| `list.created` | A list is added |
| `list.updated` | A list is renamed |
| `list.archived` | A list is archived |
| `list.restored` | A list is restored |
| `list.deleted` | A list is deleted |

### Cards

| Event | When |
|---|---|
| `card.created` | A card is created, copied, or made from a checklist item |
| `card.updated` | A card is renamed or its details change (description, priority, ...) |
| `card.moved` | A card moves to another list or board |
| `card.completed` | A card is marked complete |
| `card.reopened` | A card is marked not complete |
| `card.archived` | A card is archived |
| `card.restored` | A card is restored |
| `card.deleted` | A card is deleted |
| `card.assigned` | Someone is assigned to a card |
| `card.unassigned` | Someone is taken off a card |
| `card.due_changed` | A due date is set, changed or removed |
| `card.field_changed` | A custom field value changes |

A card moved to another board sends one `card.moved`, from the board it went to.

### Comments

| Event | When |
|---|---|
| `comment.created` | A comment is written |
| `comment.updated` | A comment is edited |
| `comment.deleted` | A comment is deleted |

### Checklists

| Event | When |
|---|---|
| `checklist_item.completed` | A checklist item is ticked |
| `checklist_item.reopened` | A checklist item is unticked |

### Attachments

| Event | When |
|---|---|
| `attachment.added` | A file is attached |
| `attachment.deleted` | A file is deleted |

### Client review

| Event | When |
|---|---|
| `review.approved` | A client approves a review |
| `review.changes_requested` | A client asks for changes |

### Automation

| Event | When |
|---|---|
| `automation.triggered` | An automation's **Send a webhook** action runs on a card |

`automation.triggered` cannot be ticked under **Events to send**. It goes only to the webhook the
action names, whatever events that webhook is set to. Its `details` carry `automation_id`,
`automation_name`, `automation_kind` and `trigger`. See [Automation](../features/automation.md).

### Test

| Event | When |
|---|---|
| `ping` | You click **Send test** on a webhook. It never fires on board activity |

```json
{
  "id": "msg_test_4be9017d2f5a3e1c",
  "type": "ping",
  "timestamp": "2026-11-20T14:10:00Z",
  "data": { "message": "Next Boards test webhook", "webhook_id": 4 }
}
```

---

## What does not send events

- **A personal Inbox.** Nothing that happens in an Inbox is sent.
- **CSV imports.** Cards imported from a CSV file send nothing. Importing a whole board sends one
  `board.created`.
- **A change that fails.** An event is sent only once the change is saved.
- **Boards the owner cannot open**, and boards outside the webhook's **Which boards**.

---

## An example

```json
{
  "id": "msg_9d7c3a15e820b46fa5c1027de6394bb8",
  "type": "card.moved",
  "timestamp": "2026-11-20T15:42:08Z",
  "data": {
    "board_id": 12,
    "card_id": 345,
    "actor": { "id": 42, "name": "Emma Clarke" },
    "via": "api",
    "card": {
      "id": 345,
      "number": 87,
      "board_id": 12,
      "list_id": 43,
      "title": "Call the printer",
      "description": "Ask for the proof by Friday.",
      "position": 1,
      "priority": "high",
      "start_date": null,
      "due": "2026-12-01",
      "due_has_time": false,
      "completed": false,
      "completed_at": null,
      "archived": false,
      "archived_at": null,
      "labels": [ { "id": 3, "title": "Design", "color": "#8e44ad" } ],
      "assignees": [ { "id": 42, "name": "Emma Clarke" } ],
      "custom_fields": {},
      "estimate_minutes": null,
      "source": "manual",
      "url": "https://www.example.com/index.php?option=com_nextboards#/board/12/card/345",
      "created_by": 42,
      "created_at": "2026-11-20T14:05:00Z",
      "updated_at": "2026-11-20T15:42:08Z"
    },
    "details": { "from_stage": 40, "to_stage": 43, "from_stage_title": "To do", "to_stage_title": "Done" }
  }
}
```

---

## Writing a consumer

- **Skip duplicates on `id`.** Retries, **Send again** from the delivery log, and two webhooks with
  the same address all deliver the same `id`. Handle each one once.
- **Expect events out of order.** A retry can arrive after a later event about the same card.
  Compare `updated_at` with what you have, and keep the newer.
- **Answer fast, work later.** Reply 2xx as soon as the request is checked and stored; anything
  slower than 5 seconds counts as a failure and is retried.
- **Check the signature first.** See [Verifying signatures](signatures.md).
