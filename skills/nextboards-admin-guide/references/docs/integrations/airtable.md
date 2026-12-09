# Airtable and Next Boards

Connect an Airtable base to your Next Boards boards: store board events as records, or turn new
records into cards. Next Boards for Joomla has no built-in Airtable connector. You connect them with
Next Boards [webhooks](../webhooks/setup.md) and its [REST API](../rest-api/getting-started.md),
through Airtable automations or an automation tool.

## What you can do

- **Store events as records**: every completed card, moved card or client approval becomes a record
  in a table, ready for Airtable views and reports.
- **Turn records into cards**: a request added to a table (from an Airtable form, for example)
  becomes a card in a list, and the record gets the card's link.
- **Track work across tools**: keep a table of cards next to your other Airtable data.

## Before you start

- For events: the **Webhooks** app is on in **Configuration → Apps**, and you may add webhooks.
- For cards: the **REST API** app is on and you have a REST API key (`nbk_...`) from
  **Configuration → REST API** with `cards:write` under **What the key may do**.
- In Airtable you need to be able to create automations in the base. Each automation run counts
  toward your Airtable plan's run limit.

## Store events as records

### Option A: Airtable's "When webhook received" trigger

1. In your base, open **Automations**, create an automation and choose the trigger **When webhook
   received**. Airtable shows a unique address.
2. In Next Boards, open **Configuration → Webhooks**, click **Add webhook**, paste the address under
   **Address**, tick the events (for example "A card is marked complete") and choose **Which boards**.
3. Click **Send test** in Next Boards, then complete a card so Airtable receives a real event. In
   Airtable, run the trigger's test to load the sample body.
4. Add the action **Create record** and fill the fields from the webhook body: for example an
   **Event ID** field from `id`, **Event** from `type`, **Card** from `data.card.title` and **Link**
   from `data.card.url`.
5. Turn the automation on.

Two limits to know:

- **Airtable does not check signatures** on this trigger. Anyone who learns the address can add
  records. Keep the address private and do not share the base's automation settings widely.
- **The same event can arrive twice** (a retry, or **Send again** in the delivery log). It carries
  the same `id`, so the **Event ID** field shows duplicates; filter or remove them in a view.

Airtable takes at most five requests a second and 100 KB per request on this trigger. A Next Boards
event is far smaller.

### Option B: through Zapier, Make or n8n

Use this to check for duplicates before creating a record, or to send the same event to several
apps. Start the flow with the tool's webhook trigger, paste its address in Next Boards as above, then
add the tool's Airtable step. See [Zapier](zapier.md), [Make](make.md) and [n8n](n8n.md).

## Turn records into cards

This runs in an Airtable automation with a script, and calls the Next Boards REST API.

### 1. Prepare the table

A table `Requests` with the fields **Title**, **Description** and **Card link** (URL).

### 2. Store the key as an Airtable secret

Add your REST API key as a secret in Airtable's Builder Hub, for example named `NB_KEY`. Do not
paste the key into the script.

### 3. Build the automation

1. Create an automation with the trigger **When record created** on `Requests` (or **When record
   matches conditions**, for example "Title is not empty").
2. Add the action **Run a script**. Under input variables add `recordId`, `title` and `description`
   from the trigger record. Under **Secrets**, add the existing secret `NB_KEY`.
3. Paste this script and change the address and ids:

```js
const BASE = 'https://www.example.com/api/index.php/v1/nextboards';
const BOARD_ID = 12;  // your board
const LIST_ID = 40;   // the list new cards go to

const { recordId, title, description } = input.config();

const res = await fetch(BASE + '/cards', {
  method: 'POST',
  headers: {
    'Authorization': 'Bearer ' + input.secret('NB_KEY'),
    'Content-Type': 'application/json',
    'Accept': 'application/json',
    'Idempotency-Key': 'airtable-' + recordId,
  },
  body: JSON.stringify({ board_id: BOARD_ID, list_id: LIST_ID, title: title, description: description || '' }),
});
const json = await res.json();

if (res.status !== 201) {
  throw new Error('Next Boards answered ' + res.status + ': ' + (json.errors?.[0]?.code ?? ''));
}

await base.getTable('Requests').updateRecordAsync(recordId, { 'Card link': json.data.url });
```

4. Test the step, then turn the automation on.

The `Idempotency-Key` uses the record id, so if Airtable runs the script twice for one record
within 24 hours, Next Boards returns the first card instead of creating a second one.

## Good to know

- A card is created as the key's owner, and its activity says **via API**.
- `due` takes `YYYY-MM-DD` for a whole day. Add it to the body if your table has a date field; see
  [Endpoint details](../rest-api/endpoint-details.md#create-a-card).
- For a regular full copy of a board, read `GET /cards?board_id=12` page by page with `cursor`; see
  [Lists and syncing](../rest-api/conventions.md#lists-and-syncing).
- Payloads contain card titles, comments and names. Share the base accordingly.

## Troubleshooting

**The automation's script fails with 401.** The secret is missing, mistyped or the key expired.
Check it under **Configuration → REST API**, **Keys** tab.

**403 `IP_NOT_ALLOWED`.** A Super User limited the REST API to some addresses, and Airtable's servers
are not among them.

**404 `NOT_FOUND`.** The key's owner cannot see `BOARD_ID`. Check with `GET /boards`.

**Next Boards shows deliveries as Waiting or Failed.** Airtable did not answer with a 2xx, for
example after the automation was turned off or deleted. Turn it back on, or point the webhook at the
new address.

## See also

- [Google Sheets](google-sheets.md)
- [Setting up webhooks](../webhooks/setup.md)
- [Payload data](../webhooks/payload.md)
- [Getting started with the REST API](../rest-api/getting-started.md)
- [Worked example & advice](../rest-api/best-practices.md)
