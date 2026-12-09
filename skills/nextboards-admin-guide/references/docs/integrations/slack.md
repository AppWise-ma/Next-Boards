# Slack and Next Boards

Post what happens on your Next Boards boards in a Slack channel: a new card, a card moved to "Done",
a client approval. Next Boards for Joomla has no built-in Slack connector, but its
[webhooks](../webhooks/setup.md) can reach Slack in two ways: through an automation tool, or through
a small relay script on your own server.

## What you can do

- Post every new card of a board in a team channel, with a link that opens the card.
- Tell a channel when a card reaches a given list, for example "Ready for review".
- Announce completed cards, or a client's approval of a review.
- Turn a Slack message into a card, through an automation tool and the
  [REST API](../rest-api/getting-started.md).

## Before you start

- **Why you cannot paste a Slack address into Next Boards.** A Slack incoming webhook expects a JSON
  body such as `{"text": "Hello"}`. Next Boards sends its own signed envelope (`id`, `type`,
  `timestamp`, `data`, see [Payload data](../webhooks/payload.md)). Slack does not understand it, so
  something has to turn one into the other.
- The **Webhooks** app is switched on in **Configuration → Apps**, and you may add webhooks (see
  [Setting up webhooks](../webhooks/setup.md#who-can-add-webhooks)).
- In Slack, you can add an app to your workspace, or ask an admin to.

## Route 1: through Zapier, Make or n8n

This needs no code and is the quickest way.

1. In your automation tool, start a new flow with a webhook trigger ("Catch Hook" in Zapier, a
   custom webhook in Make, a Webhook node in n8n) and copy its address.
2. In Next Boards, open **Configuration → Webhooks**, click **Add webhook**, paste the address under
   **Address**, tick the events under **Events to send** (for example "A card is created") and choose
   **Which boards**.
3. Click **Send test**, then create a card so the tool sees a real `card.created` event.
4. Add the tool's Slack step ("send a channel message") and build the text from the fields, for
   example `data.card.title` and `data.card.url`.

The pages [Zapier](zapier.md), [Make](make.md) and [n8n](n8n.md) walk through the trigger side.

## Route 2: a small relay script

A relay is one PHP file on any web host with HTTPS. It checks the signature, writes a line of text
and posts it to Slack.

### Create the Slack incoming webhook

1. Open `https://api.slack.com/apps` and click **Create New App** (or open an existing app).
2. Open **Incoming Webhooks** and switch on **Activate Incoming Webhooks**.
3. Click **Add New Webhook to Workspace**, choose the channel and click **Authorize**.
4. Copy the address, which looks like `https://hooks.slack.com/services/T000/B000/XXXX`. Keep it
   private: anyone who has it can post in that channel.

### Add the relay

Save this as `nb-to-slack.php` on your host and fill in the two values at the top. Better still,
read them from environment variables or a file outside the web root.

```php
<?php
$secret   = 'whsec_...';                            // the Next Boards signing secret
$slackUrl = 'https://hooks.slack.com/services/...'; // the Slack incoming webhook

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
$card  = $event['data']['card'] ?? null;
$details = $event['data']['details'] ?? [];
$sameList = $event['type'] === 'card.moved' && ($details['from_stage'] ?? null) === ($details['to_stage'] ?? 0);
if (!$card || $sameList) {          // a ping, an event without a card, or a reorder in one list
    http_response_code(200);
    exit;
}

$link = '<' . $card['url'] . '|' . htmlspecialchars($card['title'], ENT_NOQUOTES) . '>';
$text = match ($event['type']) {
    'card.created'   => "New card: $link",
    'card.moved'     => 'Moved to ' . ($details['to_stage_title'] ?? 'another board') . ": $link",
    'card.completed' => "Done: $link",
    default          => null,
};
if ($text === null) {
    http_response_code(200);
    exit;
}

$ch = curl_init($slackUrl);
curl_setopt_array($ch, [
    CURLOPT_POST           => true,
    CURLOPT_HTTPHEADER     => ['Content-Type: application/json'],
    CURLOPT_POSTFIELDS     => json_encode(['text' => $text]),
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT        => 4,
]);
curl_exec($ch);
http_response_code(curl_getinfo($ch, CURLINFO_RESPONSE_CODE) === 200 ? 200 : 502);
```

When Slack refuses or does not answer, the relay answers `502`, so Next Boards tries again later.

### Point a Next Boards webhook at the relay

1. In **Configuration → Webhooks**, click **Add webhook**.
2. **Address**: the relay, for example `https://tools.example.com/nb-to-slack.php`.
3. Tick "A card is created", "A card moves to another list or board" and "A card is marked complete".
4. Click **Add webhook**, copy the **signing secret** into `$secret`, then click **I have copied it**.
5. Click **Send test**: the relay answers `200` and posts nothing. Then create a card.

## Good to know

- Slack shows `&`, `<` and `>` in a different way, so the relay escapes the card title.
- `card.moved` is also sent when a card changes place inside its list. The relay skips those: their
  `details.from_stage` and `details.to_stage` are the same.
- Next Boards waits 5 seconds for an answer. Slack is fast, but keep the relay light.
- A retry can repeat a message if Slack posted it but the answer came late. Skip events whose
  `webhook-id` you have already handled if that matters (see [Your own code](your-own-code.md)).
- Payloads carry card titles, comments and names. Pick a channel whose members may see them.

## Troubleshooting

**The delivery log shows 401.** The relay refused the signature. Copy the current secret again with
**Show signing secret**; a **New signing secret** must be copied to the relay at once.

**The relay answers 200 but nothing appears in Slack.** The event is not one the relay handles, or
Slack refused the text. Test the Slack address alone with `curl -d '{"text":"test"}'`.

**Slack answers 403 or 404.** The Slack webhook was removed, the channel archived or the app uninstalled. Make a
new one and update `$slackUrl`.

**"The address points to a private or reserved network address".** The relay is on your local
network. Host it on a public address, or ask a Super User about **Allow addresses on this server or
the local network**.

## See also

- [Setting up webhooks](../webhooks/setup.md)
- [Payload data](../webhooks/payload.md)
- [Verifying signatures](../webhooks/signatures.md)
- [Microsoft Teams](microsoft-teams.md) and [Discord](discord.md)
- [Your own code](your-own-code.md)
