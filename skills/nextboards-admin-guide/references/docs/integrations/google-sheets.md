# Google Sheets and Next Boards

Keep a Google Sheets spreadsheet in step with your Next Boards boards: log every completed card as
a row, keep a live list of a board's cards, or turn rows into cards. Next Boards for Joomla has no
built-in Google Sheets connector; you connect them with its [webhooks](../webhooks/setup.md) and
its [REST API](../rest-api/getting-started.md), through an automation tool or Google Apps Script.

## What you can do

- **Log events as rows**: one row per completed card, moved card or client approval.
- **Turn rows into cards**: requests typed into a sheet become cards in a list.
- **Keep a card list**: a sheet that refreshes every hour with a board's cards, for reports and
  charts.

## Before you start

- For rows from events: the **Webhooks** app is on in **Configuration → Apps**, and you may add
  webhooks.
- For cards from rows, or a card list: the **REST API** app is on, and you have a REST API key
  (`nbk_...`) from **Configuration → REST API**. Tick only what the script needs under **What the key
  may do**: `cards:write` to create cards, `cards:read` to read them.
- The board and list ids: `GET /boards/{id}` lists a board's lists with their ids (see
  [Endpoint details](../rest-api/endpoint-details.md)).

## Log events as rows (automation tool)

Use Zapier, Make or n8n between Next Boards and the sheet.

1. Start a flow with a webhook trigger in your tool and copy its address.
2. In Next Boards, open **Configuration → Webhooks**, click **Add webhook**, paste it under
   **Address** and tick the events, for example "A card is marked complete".
3. Click **Send test**, then complete a card so the tool sees the fields.
4. Add the tool's Google Sheets "add a row" step. Map columns to `id`, `type`, `timestamp`,
   `data.card.title`, `data.card.url` and `data.actor.name`.
5. Before adding the row, look up `id` in the sheet and skip the event if it is already there: a
   retry delivers the same `id` again.

See [Zapier](zapier.md), [Make](make.md) and [n8n](n8n.md).

**Why not an Apps Script web app as the address?** Apps Script answers a POST to a web app with a
`302` redirect, and Next Boards does not follow redirects: it counts the delivery as failed and
retries it, while your script has already run. You get duplicate rows and deliveries marked
**Failed**. Apps Script also does not hand the script the request headers, so it cannot check the
signature. Use an automation tool or a [relay of your own](your-own-code.md) instead.

## Turn rows into cards (Apps Script)

Here the script calls Next Boards, so none of the problems above apply.

### 1. Prepare the sheet

Make a sheet named `Requests` with the headings **Title**, **Description**, **Due**, **Card** and
**Error** in row 1. The script fills **Card** with the card's link.

### 2. Store the key

In the spreadsheet, open **Extensions → Apps Script**. Under **Project Settings → Script
Properties**, add the property `NB_KEY` with your key as its value. Never paste the key into the
code.

### 3. Add the script

```js
const BASE = 'https://www.example.com/api/index.php/v1/nextboards';
const BOARD_ID = 12;   // your board
const LIST_ID = 40;    // the list new cards go to

function onOpen() {
  SpreadsheetApp.getUi().createMenu('Next Boards')
    .addItem('Send new rows as cards', 'sendRows')
    .addItem('Refresh the card list', 'pullCards')
    .addToUi();
}

function call(method, path, body, idempotencyKey) {
  const headers = {
    Authorization: 'Bearer ' + PropertiesService.getScriptProperties().getProperty('NB_KEY'),
    Accept: 'application/json',
  };
  if (idempotencyKey) headers['Idempotency-Key'] = idempotencyKey;
  const res = UrlFetchApp.fetch(BASE + path, {
    method: method,
    contentType: 'application/json',
    headers: headers,
    payload: body ? JSON.stringify(body) : undefined,
    muteHttpExceptions: true,
  });
  return { status: res.getResponseCode(), json: JSON.parse(res.getContentText() || '{}') };
}

function sendRows() {
  const sheet = SpreadsheetApp.getActive().getSheetByName('Requests');
  const rows = sheet.getDataRange().getValues();
  for (let i = 1; i < rows.length; i++) {
    const [title, description, due, card] = rows[i];
    if (!title || card) continue;
    const body = { board_id: BOARD_ID, list_id: LIST_ID, title: String(title), description: String(description || '') };
    if (due instanceof Date) body.due = Utilities.formatDate(due, Session.getScriptTimeZone(), 'yyyy-MM-dd');
    const res = call('post', '/cards', body, 'sheet-' + sheet.getSheetId() + '-row-' + (i + 1));
    if (res.status === 201) {
      sheet.getRange(i + 1, 4, 1, 2).setValues([[res.json.data.url, '']]);
    } else {
      sheet.getRange(i + 1, 5).setValue(res.status + ' ' + ((res.json.errors || [])[0] || {}).code);
    }
  }
}
```

Save, reload the spreadsheet and use **Next Boards → Send new rows as cards**. The first run asks
you to authorise the script to reach outside services.

## Keep a card list (Apps Script)

Add this function to the same script. It reads the board page by page with the `cursor` and writes
one row per open card into a sheet named `Cards`.

```js
function pullCards() {
  const out = [['Number', 'Title', 'List id', 'Due', 'Completed', 'Link']];
  let cursor = '';
  do {
    const res = call('get', '/cards?board_id=' + BOARD_ID + '&limit=100' + (cursor ? '&cursor=' + encodeURIComponent(cursor) : ''));
    if (res.status !== 200) throw new Error('Next Boards answered ' + res.status);
    res.json.data.forEach(c => out.push([c.number, c.title, c.list_id, c.due || '', c.completed, c.url]));
    cursor = res.json.meta.next_cursor;
  } while (cursor);
  const sheet = SpreadsheetApp.getActive().getSheetByName('Cards');
  sheet.clearContents();
  sheet.getRange(1, 1, out.length, out[0].length).setValues(out);
}
```

To refresh it on its own, open **Triggers** in the Apps Script editor, add a trigger for `pullCards`
and choose a time-driven one, for example every hour.

## Good to know

- `onOpen` only builds the menu. Do not call the API from a simple `onEdit` trigger: simple triggers
  cannot reach outside services. Use the menu or an installable trigger.
- The `Idempotency-Key` makes a retry of the same row safe for 24 hours.
- A key acts as its owner: cards are created under that person's name, followed by **via API**.

## Troubleshooting

**401 `INVALID_KEY`.** The `NB_KEY` property is missing, mistyped, expired or revoked. Some hosts
drop the `Authorization` header; see [Getting started](../rest-api/getting-started.md#authentication).

**403 `IP_NOT_ALLOWED`.** A Super User set **Allowed addresses**, and Google's servers are not in it.

**422 `IDEMPOTENCY_MISMATCH`.** A row was inserted above rows already sent within the last 24
hours, so its row number was used for another request. Move the new row to the end of the sheet.

**404 `NOT_FOUND`.** The key's owner cannot see `BOARD_ID`, or the id is wrong. Check it with
`GET /boards`, which lists the boards the key can see.

## See also

- [Airtable](airtable.md)
- [Setting up webhooks](../webhooks/setup.md)
- [Getting started with the REST API](../rest-api/getting-started.md)
- [Conventions & errors](../rest-api/conventions.md)
- [Worked example & advice](../rest-api/best-practices.md)
