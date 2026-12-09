# Your own code and Next Boards

Connect Next Boards to your own application, script or server: receive its webhooks, and read and
change boards through its REST API. This page gives a complete, minimal webhook receiver in Node.js
and in PHP, and a small REST API client with safe retries and paging. It is the starting point for
any service Next Boards for Joomla has no ready-made connection to.

## What you can do

- **React to board events** in your app: a card created, moved or completed, a comment written,
  a client's approval. See [Payload data](../webhooks/payload.md) for every event.
- **Create and change cards** from your own forms, CRM or help desk with the
  [REST API](../rest-api/getting-started.md).
- **Keep a copy in sync**: webhooks tell you what changed, the API's `updated_since` lists catch up
  after downtime.
- **Build relays** to services such as [Slack](slack.md), [Microsoft Teams](microsoft-teams.md),
  [Discord](discord.md), [GitHub](github.md) or [GitLab](gitlab.md).

## Before you start

- For webhooks: the **Webhooks** app is on in **Configuration → Apps**, and you may add webhooks
  (see [Setting up webhooks](../webhooks/setup.md)).
- For the API: the **REST API** app is on, and you have a REST API key (`nbk_...`) from
  **Configuration → REST API** with only the permissions your code needs.
- Your receiver needs a public HTTPS address. Next Boards refuses addresses on the server itself or
  a private network unless a Super User allows them.

## The rules a receiver follows

1. **Check the signature on the raw body**, before parsing it. See
   [Verifying signatures](../webhooks/signatures.md).
2. **Refuse old requests**: a `webhook-timestamp` more than five minutes away from now.
3. **Skip duplicates on `webhook-id`**. Retries, **Send again** and two webhooks with the same address
   all deliver the same id.
4. **Answer any 2xx within 5 seconds**, then do the slow work. A slower answer counts as a failure
   and is retried (after 1 minute, 5 minutes, 30 minutes and so on, 8 tries in about two days).
5. **Expect events out of order.** Compare `updated_at` before overwriting your copy of a card.

## A receiver in Node.js

Node.js 18 or newer, no packages. Start it with `NB_WEBHOOK_SECRET=whsec_... node receiver.mjs`
behind your HTTPS proxy.

```js
// receiver.mjs
import { createServer } from 'node:http';
import { createHmac, timingSafeEqual } from 'node:crypto';
import { mkdirSync } from 'node:fs';

const SECRET = process.env.NB_WEBHOOK_SECRET;
const SEEN = './seen';                       // one folder per handled event id
mkdirSync(SEEN, { recursive: true });

function verify(secret, headers, rawBody) {
  const key = Buffer.from(secret.replace(/^whsec_/, ''), 'base64');
  const signed = `${headers['webhook-id']}.${headers['webhook-timestamp']}.${rawBody}`;
  const expected = 'v1,' + createHmac('sha256', key).update(signed).digest('base64');
  const given = String(headers['webhook-signature'] ?? '').split(' ');
  return given.some((s) => s.length === expected.length && timingSafeEqual(Buffer.from(s), Buffer.from(expected)));
}

function firstTime(id) {
  try {
    mkdirSync(`${SEEN}/${id.replace(/\W/g, '')}`);   // fails if it exists
    return true;
  } catch (e) {
    if (e.code === 'EEXIST') return false;
    throw e;
  }
}

async function handle(event) {
  // The slow work: update your database, call other services.
  console.log(event.type, event.data.card?.title ?? '');
}

createServer((req, res) => {
  const chunks = [];
  let size = 0;
  req.on('data', (c) => {
    size += c.length;
    if (size > 1_000_000) req.destroy(); else chunks.push(c);
  });
  req.on('end', () => {
    const raw = Buffer.concat(chunks).toString('utf8');
    const age = Math.abs(Date.now() / 1000 - Number(req.headers['webhook-timestamp']));
    if (req.method !== 'POST' || !(age <= 300) || !verify(SECRET, req.headers, raw)) {
      res.writeHead(401).end();
      return;
    }
    res.writeHead(200).end();                        // answer at once
    if (!firstTime(req.headers['webhook-id'])) return; // already handled
    setImmediate(() => handle(JSON.parse(raw)).catch(console.error));
  });
}).listen(3000);
```

The `verify()` function is the one in [Verifying signatures](../webhooks/signatures.md).

## A receiver in PHP

Two files: `receiver.php` in the web root checks and stores each event in a folder `nb-events`
next to the web root; `process.php`, run by cron every minute, does the work. Set `NB_WEBHOOK_SECRET` in the server's environment.

```php
<?php
// receiver.php
$secret = getenv('NB_WEBHOOK_SECRET');
$dir    = __DIR__ . '/../nb-events';             // outside the web root

$body = file_get_contents('php://input');
$id   = $_SERVER['HTTP_WEBHOOK_ID'] ?? '';
$ts   = $_SERVER['HTTP_WEBHOOK_TIMESTAMP'] ?? '';

if ($id === '' || abs(time() - (int) $ts) > 300) {
    http_response_code(400);
    exit;
}

$key      = base64_decode(substr($secret, strlen('whsec_')));
$expected = 'v1,' . base64_encode(hash_hmac('sha256', "$id.$ts.$body", $key, true));
$ok       = false;

foreach (explode(' ', $_SERVER['HTTP_WEBHOOK_SIGNATURE'] ?? '') as $candidate) {
    if (hash_equals($expected, $candidate)) {
        $ok = true;
    }
}

if (!$ok) {
    http_response_code(401);
    exit;
}

// Files are named after the event id, so a duplicate finds its file already there.
// Mode 'x' fails when the file exists; the rename hands over a complete file only.
$base = "$dir/" . preg_replace('/\W/', '', $id);

if (!file_exists("$base.json") && !file_exists("$base.done") && ($fh = @fopen("$base.part", 'x'))) {
    fwrite($fh, $body);
    fclose($fh);
    rename("$base.part", "$base.json");
}

http_response_code(200);
```

```php
<?php
// process.php: outside the web root, next to the nb-events folder.
// Run it every minute, for example: * * * * * php /path/to/process.php
$dir = __DIR__ . '/nb-events';

foreach (glob("$dir/*.json") as $file) {
    $event = json_decode(file_get_contents($file), true);

    // The slow work goes here, for example:
    error_log($event['type'] . ' ' . ($event['data']['card']['title'] ?? ''));

    rename($file, substr($file, 0, -5) . '.done');   // keep the id to skip duplicates
}

// Retries stop after about two days: forget ids older than a week.
foreach (glob("$dir/*.done") as $file) {
    if (filemtime($file) < time() - 7 * 86400) {
        unlink($file);
    }
}
```

## Calling the REST API

Send the key in `Authorization: Bearer nbk_...` (or `X-NextBoards-Token` where the host drops that
header). This helper retries a `429` after `Retry-After` and a `5xx` with the same
`Idempotency-Key`, so a change never runs twice.

```js
const BASE = 'https://www.example.com/api/index.php/v1/nextboards';
const KEY = process.env.NB_API_KEY;

async function nb(method, path, body, idempotencyKey) {
  for (let attempt = 0; attempt < 5; attempt++) {
    const res = await fetch(BASE + path, {
      method,
      headers: {
        Authorization: `Bearer ${KEY}`,
        Accept: 'application/json',
        ...(body ? { 'Content-Type': 'application/json' } : {}),
        ...(idempotencyKey ? { 'Idempotency-Key': idempotencyKey } : {}),
      },
      body: body ? JSON.stringify(body) : undefined,
    });
    if (res.status === 429 || res.status >= 500) {
      const wait = Number(res.headers.get('Retry-After')) || 2 ** attempt;
      await new Promise((r) => setTimeout(r, wait * 1000));
      continue;
    }
    const json = res.status === 204 ? {} : await res.json();
    if (!res.ok) throw new Error(`${res.status} ${json.errors?.[0]?.code}`);
    return json;
  }
  throw new Error('Next Boards did not answer');
}

// One new key per action; reuse it only to retry that action.
const { data: card } = await nb('POST', '/cards',
  { board_id: 12, list_id: 40, title: 'Call the printer', due: '2026-12-01' },
  crypto.randomUUID());
console.log(card.id, card.url);
```

### Paging and catching up

Lists come a page at a time, oldest change first. Follow `meta.next_cursor` until it is `null`, and
keep the newest `updated_at` for next time:

```js
async function syncCards(boardId, since) {
  let cursor = null;
  let newest = since;
  do {
    const q = new URLSearchParams({ board_id: boardId, limit: 100, archived: 'all' });
    if (since) q.set('updated_since', since);
    if (cursor) q.set('cursor', cursor);
    const { data, meta } = await nb('GET', '/cards?' + q);
    for (const c of data) {
      // save c in your database here
      if (!newest || c.updated_at > newest) newest = c.updated_at;
    }
    cursor = meta.next_cursor;
  } while (cursor);
  return newest;   // pass it as `since` next time
}
```

The filter is "at or after", so the last card of the previous run comes again: skip it by `id`.

The same with curl:

```bash
curl "https://www.example.com/api/index.php/v1/nextboards/cards?board_id=12&limit=100&updated_since=2026-11-20T14:05:00Z" \
  -H "Authorization: Bearer nbk_your_key"

curl -X POST "https://www.example.com/api/index.php/v1/nextboards/cards" \
  -H "Authorization: Bearer nbk_your_key" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: order-1042-card" \
  -d '{"board_id": 12, "list_id": 40, "title": "Call the printer"}'
```

## Good to know

- The Standard Webhooks libraries can check Next Boards signatures too; see
  [Verifying signatures](../webhooks/signatures.md).
- The receivers mark an event as seen before the slow work. If that work can fail, keep the event
  and try it again yourself; Next Boards already has its 2xx.
- The OpenAPI file at `https://www.example.com/media/com_nextboards/openapi.yaml` describes every
  endpoint and field, and can generate a client library.
- Use one key per integration, and keep keys and secrets on your server, never in a web page.

## Troubleshooting

**Every request fails the signature check.** The body was parsed before the check (a JSON
middleware), or the secret is not the current one. Check the raw bytes, and copy the secret again
with **Show signing secret**.

**Deliveries are retried although your code ran.** The answer took more than 5 seconds. Answer
first, work afterwards.

**`409 IDEMPOTENCY_IN_PROGRESS`.** The first request with that key is still running. Wait one second
and retry with the same key.

**`422 VALIDATION_FAILED` with `source.pointer`.** That field is unknown or invalid. The API refuses
fields it does not know, so a typo never passes silently.

## See also

- [Setting up webhooks](../webhooks/setup.md)
- [Payload data](../webhooks/payload.md)
- [Verifying signatures](../webhooks/signatures.md)
- [Conventions & errors](../rest-api/conventions.md)
- [Worked example & advice](../rest-api/best-practices.md)
