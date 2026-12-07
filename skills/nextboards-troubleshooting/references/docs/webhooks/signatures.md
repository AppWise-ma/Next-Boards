# Verifying signatures

## Verifying deliveries are genuine

Every webhook has its own **signing secret**. Give it to the receiver and check every request with
it before acting on it.

An address is not a secret: it can be guessed, logged by a proxy, or leak from a config file.
Without the check, anyone who learns the address can post made-up events to your integration. With
it, a forged request fails the check and is thrown away.

Tools such as Zapier can skip the check; your own code should do it. Check the signature **before**
parsing or acting on the body, not after.

### What every request carries

| Header | Example | |
|---|---|---|
| `webhook-id` | `msg_2f7c1d9e8a0b4c6d5e3f1a2b9c8d7e6f` | The event's id. The same event sent to several webhooks, and every retry, keeps it: use it to skip a duplicate |
| `webhook-timestamp` | `1795183500` | When this try was sent (Unix seconds) |
| `webhook-signature` | `v1,g0hM9SsE+OTPJTGt/tmIKtSyZlE3uFJELVlNIOLJ1OE=` | `v1,` followed by the signature |
| `X-NextBoards-Event` | `card.created` | The event, as in `type` |
| `X-NextBoards-Delivery` | `1287` | The delivery's number in the delivery log (not on a test) |
| `Content-Type` | `application/json` | |
| `User-Agent` | `NextBoards-Webhook/1.0` | |

### The Standard Webhooks signature

The signature follows the [Standard Webhooks](https://www.standardwebhooks.com/) format, so their
libraries can check it with no custom code.

The signed content is the three parts joined by full stops:

```http
{webhook-id}.{webhook-timestamp}.{raw body}
```

The signature is the **base64** of the HMAC-SHA256 of that text. The key is the secret without its
`whsec_` start, **base64-decoded**: the bytes, not the text you see.

In Node.js:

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

In PHP:

```php
$body = file_get_contents('php://input');
$id   = $_SERVER['HTTP_WEBHOOK_ID'] ?? '';
$ts   = $_SERVER['HTTP_WEBHOOK_TIMESTAMP'] ?? '';

// Refuse an old request before checking the signature: a signature stays valid forever,
// so without this a captured request could be sent to you again and again.
if (!$ts || abs(time() - (int) $ts) > 300) {
    http_response_code(400);
    exit;
}

$key      = base64_decode(substr($YOUR_SECRET, strlen('whsec_')));
$expected = 'v1,' . base64_encode(hash_hmac('sha256', "$id.$ts.$body", $key, true));

// The header is a space-separated list: accept the request if any entry matches.
$ok = false;

foreach (explode(' ', $_SERVER['HTTP_WEBHOOK_SIGNATURE'] ?? '') as $candidate) {
    if (hash_equals($expected, $candidate)) {
        $ok = true;
    }
}

if (!$ok) {
    http_response_code(401);
    exit;
}
```

Check the body exactly as it arrived, before any JSON parsing: parsing it and printing it again
changes the bytes, and the check fails. Compare with a constant-time function, as both examples do.
The **Usage** tab of the Webhooks page shows the same Node.js example, and the secret's dialog
shows it right after you add a webhook.

### Your signing secret

A new webhook gets a secret in the form `whsec_` followed by base64. It is shown right after you
save, and again whenever its owner clicks **Show signing secret** in the webhook's menu. Only the
owner can see it, a Super User included. Until someone has copied it, the **Health** tab lists the
webhook under "Signing secret not copied yet".

**New signing secret** in the webhook's menu replaces the secret at once, after a confirmation.
Requests are signed with the new one straight away: give it to the receiver at the same time, or it
will refuse them. Other webhooks are not affected.

### Retries are signed again

Every try is signed when it is sent, not when the event happened:

- `webhook-timestamp` is the time of **this try**, so a retry an hour later still passes a
  five-minute replay window. `webhook-id` and the body are unchanged.
- The signature is made with the secret that is set **at the time of the try**. After you make a new
  secret, retries of older events are signed with the new one. Switch the receiver to the new secret
  promptly, or its checks fail and the retries go on until they give up.
