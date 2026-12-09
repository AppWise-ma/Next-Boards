# Microsoft Teams and Next Boards

Post card updates from Next Boards in a Microsoft Teams channel or chat. Next Boards for Joomla has
no built-in Teams connector, and Teams now receives webhooks only through its **Workflows** app. This
page shows the two ways to connect them: an automation tool, or a small relay script that sends
Teams the card format it expects.

## What you can do

- Post new cards of a board in a channel, with an **Open card** button.
- Tell a channel when a card reaches a list such as "Ready for review", or is completed.
- Alert a chat when a client asks for changes on a review.
- Create cards from Teams through an automation tool and the [REST API](../rest-api/getting-started.md).

## Before you start

- **The old "Incoming Webhook" connector is gone.** Microsoft retired Office 365 Connectors in
  Teams, including connector-based incoming webhooks, in May 2026. Use a Workflows webhook instead.
  Addresses made with the old connector no longer post.
- **Teams cannot read a Next Boards webhook directly.** A Workflows webhook expects an Adaptive Card
  or a MessageCard. Next Boards sends its own signed envelope (see
  [Payload data](../webhooks/payload.md)), so something must convert it.
- The **Webhooks** app is on in **Configuration → Apps**, and you may add webhooks (see
  [Setting up webhooks](../webhooks/setup.md#who-can-add-webhooks)).

## Route 1: through Zapier, Make or n8n

1. Start a flow with a webhook trigger in your tool and copy its address.
2. In Next Boards, open **Configuration → Webhooks**, click **Add webhook**, paste it under
   **Address**, tick the events under **Events to send** and choose **Which boards**.
3. Click **Send test**, then make a real change (create a card) so the tool sees the fields.
4. Add the tool's Microsoft Teams step to post a message, using fields such as `data.card.title` and
   `data.card.url`.

See [Zapier](zapier.md), [Make](make.md) and [n8n](n8n.md) for the trigger side.

## Route 2: a Workflows webhook and a relay script

### Create the Workflows webhook in Teams

1. In Teams, open the channel, click **More options (...)** next to it, then **Workflows**.
2. Pick the template **Send webhook alerts to a channel** (for a chat: **Send webhook alerts to a
   chat**). The variants "from specific people" or "from people in an org" ask for a Microsoft
   sign-in, which a relay cannot give.
3. Choose the team and channel, click **Save**, and copy the webhook link.

Keep the link private: anyone who has it can post in that channel. The workflow belongs to the
person who made it; add a co-owner so it keeps running if they leave.

### Add the relay

Save this as `nb-to-teams.php` on a web host with HTTPS. It checks the signature exactly as
[Verifying signatures](../webhooks/signatures.md) describes, then posts an Adaptive Card.

```php
<?php
$secret   = 'whsec_...';                  // the Next Boards signing secret
$teamsUrl = 'https://...';                // the Workflows webhook link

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
$text  = match ($event['type']) {
    'card.created'             => 'New card: ',
    'card.completed'           => 'Done: ',
    'review.changes_requested' => 'The client asked for changes: ',
    default                    => null,
};
if (!$card || $text === null) {     // a ping, or an event we do not post
    http_response_code(200);
    exit;
}

$message = [
    'type'        => 'message',
    'attachments' => [[
        'contentType' => 'application/vnd.microsoft.card.adaptive',
        'content'     => [
            '$schema' => 'http://adaptivecards.io/schemas/adaptive-card.json',
            'type'    => 'AdaptiveCard',
            'version' => '1.2',
            'body'    => [['type' => 'TextBlock', 'text' => $text . $card['title'], 'wrap' => true]],
            'actions' => [['type' => 'Action.OpenUrl', 'title' => 'Open card', 'url' => $card['url']]],
        ],
    ]],
];

$ch = curl_init($teamsUrl);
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

If Teams refuses or does not answer, the relay answers `502` and Next Boards tries again later.

### Point a Next Boards webhook at the relay

1. In **Configuration → Webhooks**, click **Add webhook**.
2. **Address**: the relay, for example `https://tools.example.com/nb-to-teams.php`.
3. Tick "A card is created", "A card is marked complete" and, with client reviews,
   "A client asks for changes".
4. Click **Add webhook**, copy the **signing secret** into `$secret` and click **I have copied it**.
5. Click **Send test** (the relay answers `200` and posts nothing), then create a card.

## Good to know

- Teams limits a message to 28 KB and throttles more than four requests a second. One card per
  event stays far below both.
- The workflow runs in Power Automate; its run history shows what Teams received.
- Card titles, comments and names travel in the payload. Choose the channel accordingly.

## Troubleshooting

**Teams posts nothing, the delivery log says Delivered.** The relay skipped the event (only the
three types above are posted). Open the workflow's run history: no run means the relay never
called it.

**The workflow run fails.** The template could not read the body. Send the Adaptive Card shape
shown above, with the card inside `attachments`.

**401 in the delivery log.** The relay refused the signature. Copy the current secret with **Show
signing secret**.

**An old connector address stopped working.** Office 365 Connectors were retired. Create a
Workflows webhook as above and update the relay.

## See also

- [Setting up webhooks](../webhooks/setup.md)
- [Payload data](../webhooks/payload.md)
- [Verifying signatures](../webhooks/signatures.md)
- [Slack](slack.md) and [Discord](discord.md)
- [Your own code](your-own-code.md)
