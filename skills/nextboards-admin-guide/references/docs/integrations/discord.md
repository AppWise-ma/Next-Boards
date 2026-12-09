# Discord and Next Boards

Send Next Boards activity to a Discord channel: new cards, cards moved between lists, new comments.
Next Boards for Joomla has no built-in Discord connector. Its [webhooks](../webhooks/setup.md) reach
Discord through an automation tool or a small relay script that turns each event into a Discord
message.

## What you can do

- Post every new card of a community or project board in a channel.
- Share card moves ("Moved to In progress") so a team sees work progress.
- Echo new comments on a board into a channel.
- Collect ideas from Discord as cards, through an automation tool and the
  [REST API](../rest-api/getting-started.md).

## Before you start

- **A Next Boards webhook cannot post to Discord on its own.** A Discord webhook expects a body such
  as `{"content": "Hello"}`, or embeds. Next Boards sends a signed envelope (`id`, `type`,
  `timestamp`, `data`, see [Payload data](../webhooks/payload.md)). Discord refuses it because it has
  no `content`, so something must convert it.
- In Discord you need the **Manage Webhooks** permission on the server or channel.
- The **Webhooks** app is on in **Configuration → Apps**, and you may add webhooks (see
  [Setting up webhooks](../webhooks/setup.md#who-can-add-webhooks)).

## Route 1: through Zapier, Make or n8n

1. Start a flow with a webhook trigger in your tool and copy its address.
2. In Next Boards, open **Configuration → Webhooks**, click **Add webhook**, paste the address under
   **Address**, tick events under **Events to send** and choose **Which boards**.
3. Click **Send test**, then create a card so the tool sees a real event.
4. Add the tool's Discord step (or a plain HTTP request to your Discord webhook) with a message built
   from `data.card.title` and `data.card.url`.

See [Zapier](zapier.md), [Make](make.md) and [n8n](n8n.md).

## Route 2: a Discord webhook and a relay script

### Create the Discord webhook

1. In Discord, open **Server Settings → Integrations → Webhooks**.
2. Create a new webhook, give it a name (for example "Next Boards") and choose the channel.
3. Click **Copy Webhook URL**. It looks like `https://discord.com/api/webhooks/<id>/<token>`. Keep it
   private: anyone with it can post in the channel.

### Add the relay

Save this as `nb-to-discord.php` on a web host with HTTPS and fill in the two values.

```php
<?php
$secret     = 'whsec_...';                              // the Next Boards signing secret
$discordUrl = 'https://discord.com/api/webhooks/...';   // the Discord webhook

function nb_verified(string $secret, string $body): bool
{
    $id = $_SERVER['HTTP_WEBHOOK_ID'] ?? '';
    $ts = $_SERVER['HTTP_WEBHOOK_TIMESTAMP'] ?? '';
    if ($id === '' || abs(time() - (int) $ts) > 300) {
        return false;
    }
    $key      = base64_decode(substr($secret, strlen('whsec_')));
    $expected = 'v1,' . base64_encode(hash_hmac('sha256', "$id.$ts.$body", $key, true));
    foreach (explode(' ', $_SERVER['HTTP_WEBHOOK_SIGNATURE'] ?? '') as $candidate) {
        if (hash_equals($expected, $candidate)) {
            return true;
        }
    }
    return false;
}

$body = file_get_contents('php://input');
if (!nb_verified($secret, $body)) {
    http_response_code(401);
    exit;
}

$event = json_decode($body, true);
$data  = $event['data'];
$card  = $data['card'] ?? null;
$d     = $data['details'] ?? [];
$text  = match ($event['type']) {
    'card.created'    => "New card: **{$card['title']}**",
    'card.moved'      => "**{$card['title']}** moved to " . ($d['to_stage_title'] ?? 'another board'),
    'comment.created' => ($data['comment']['author']['name'] ?? 'Someone') . " commented on **{$card['title']}**",
    default           => null,
};
$sameList = $event['type'] === 'card.moved' && ($d['from_stage'] ?? null) === ($d['to_stage'] ?? 0);
if (!$card || $text === null || $sameList) {   // a ping, an event we skip, a reorder in one list
    http_response_code(200);
    exit;
}

$message = [
    'content'          => mb_substr($text . "\n" . $card['url'], 0, 2000),
    'allowed_mentions' => ['parse' => []],   // never ping @everyone from a card title
];

$ch = curl_init($discordUrl);
curl_setopt_array($ch, [
    CURLOPT_POST           => true,
    CURLOPT_HTTPHEADER     => ['Content-Type: application/json'],
    CURLOPT_POSTFIELDS     => json_encode($message),
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT        => 4,
]);
curl_exec($ch);
$status = curl_getinfo($ch, CURLINFO_RESPONSE_CODE);
http_response_code($status >= 200 && $status < 300 ? 200 : 502);
```

Discord answers `204 No Content` when the message is posted. Any other answer makes the relay
answer `502`, and Next Boards tries again later.

### Point a Next Boards webhook at the relay

1. In **Configuration → Webhooks**, click **Add webhook**.
2. **Address**: the relay, for example `https://tools.example.com/nb-to-discord.php`.
3. Tick "A card is created", "A card moves to another list or board" and "A comment is written".
4. Click **Add webhook**, copy the **signing secret** into `$secret` and click **I have copied it**.
5. Click **Send test**, then create a card.

## Good to know

- A Discord message holds up to 2000 characters in `content`; the relay cuts longer text.
- `allowed_mentions` with an empty `parse` list stops a card title such as "@everyone" from
  notifying the whole server.
- Comment events are sent while the Comments app is on.
- `card.moved` also fires when a card changes place inside its list. The relay skips those (same
  `from_stage` and `to_stage` in `details`).
- Card titles, comments and names are in the payload. On a public server, pick a private channel or
  only the events you are happy to share.

## Troubleshooting

**The delivery log shows 401.** The relay refused the signature. Copy the current secret with
**Show signing secret** into the relay.

**The delivery log shows 502 again and again.** Discord refused the message. Test the Discord
address alone: `curl -H "Content-Type: application/json" -d '{"content":"test"}' <url>`. A 404 means
the Discord webhook was deleted.

**Messages stop for a while.** Discord rate-limits webhooks. The relay answers `502`, and Next
Boards retries after 1 minute, then 5, then 30.

**Nothing arrives at all.** Click **Send test** on the webhook in Next Boards and read the answer.
The relay must be on a public HTTPS address.

## See also

- [Setting up webhooks](../webhooks/setup.md)
- [Payload data](../webhooks/payload.md)
- [Verifying signatures](../webhooks/signatures.md)
- [Slack](slack.md) and [Microsoft Teams](microsoft-teams.md)
- [Your own code](your-own-code.md)
