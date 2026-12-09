# GitLab and Next Boards

Connect GitLab issues to your Next Boards boards: a new issue in a GitLab project becomes a card, and
a card moved to a "Send to GitLab" list opens an issue. Next Boards for Joomla has no built-in GitLab
connector. You link them with a GitLab webhook, a small relay script and the Next Boards
[REST API](../rest-api/getting-started.md), and in the other direction with Next Boards
[webhooks](../webhooks/setup.md).

## What you can do

- **Issue to card**: each new issue becomes a card in a list, with the issue's link in its
  description.
- **Card to issue**: moving a card to a chosen list opens an issue in a GitLab project.
- **Without code**: Zapier, Make and n8n have GitLab steps; see [Zapier](zapier.md),
  [Make](make.md) and [n8n](n8n.md).

## Before you start

- GitLab CI pipelines do not start on issue events, so issue to card uses a GitLab **project
  webhook** and a relay instead of a pipeline.
- The **REST API** app is on in **Configuration → Apps**, and you have a REST API key (`nbk_...`)
  with `cards:write` under **What the key may do**.
- For card to issue: the **Webhooks** app is on, you may add webhooks, and you have a GitLab
  access token with the `api` scope on the project.
- In GitLab you need the Maintainer or Owner role on the project to add a webhook.
- A web host with HTTPS for the relay, and the board and list ids (`GET /boards/{id}`).

## Issue to card

### 1. Add the relay

Save this as `gitlab-to-nb.php` on your host. GitLab's **signing token** uses the same signature
scheme as Next Boards (`webhook-id`, `webhook-timestamp`, `webhook-signature`, a `whsec_` key), so
one check works for both.

```php
<?php
$gitlabToken = 'whsec_...';          // the GitLab webhook's signing token
$nbBase      = 'https://www.example.com/api/index.php/v1/nextboards';
$nbKey       = 'nbk_...';            // cards:write
$boardId     = 12;
$listId      = 40;

function signed(string $secret, string $body): bool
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
if (!signed($gitlabToken, $body)) {
    http_response_code(401);
    exit;
}

$hook  = json_decode($body, true);
$issue = $hook['object_attributes'] ?? [];
if (($hook['object_kind'] ?? '') !== 'issue' || ($issue['action'] ?? '') !== 'open') {
    http_response_code(200);        // another event: nothing to do
    exit;
}

$ch = curl_init("$nbBase/cards");
curl_setopt_array($ch, [
    CURLOPT_POST           => true,
    CURLOPT_HTTPHEADER     => [
        "Authorization: Bearer $nbKey",
        'Content-Type: application/json',
        'Idempotency-Key: gitlab-issue-' . $issue['id'],
    ],
    CURLOPT_POSTFIELDS     => json_encode([
        'board_id'    => $boardId,
        'list_id'     => $listId,
        'title'       => $issue['title'],
        'description' => 'GitLab issue: ' . $issue['url'],
    ]),
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT        => 5,
]);
curl_exec($ch);
http_response_code(curl_getinfo($ch, CURLINFO_RESPONSE_CODE) === 201 ? 200 : 502);
```

The `Idempotency-Key` uses the issue's id, so a repeated delivery within 24 hours does not create a
second card.

### 2. Add the GitLab webhook

1. In the project, open **Settings → Webhooks** and select **Add new webhook**.
2. **URL**: the relay, for example `https://tools.example.com/gitlab-to-nb.php`.
3. Select **Generate signing token**, copy it (it is shown once) into `$gitlabToken`.
4. Under **Trigger**, tick **Issues events**, then select **Add webhook**.
5. Open an issue. A card appears in the list.

**Older GitLab without signing tokens?** Use the **Secret token** field instead. GitLab sends it as
plain text in the `X-Gitlab-Token` header: compare it with `hash_equals()` instead of calling
`signed()`.

## Card to issue

1. Add a list named **Send to GitLab** on your board.
2. Use the relay from [GitHub](github.md#card-to-issue-with-a-webhook-and-a-relay), with the Next
   Boards check, the list name and the "one issue per event" marker unchanged. Add
   `$gitlabAccessToken` at the top and replace the GitHub request with GitLab's:

```php
$ch = curl_init('https://gitlab.com/api/v4/projects/' . rawurlencode('your-group/your-project') . '/issues');
curl_setopt_array($ch, [
    CURLOPT_POST           => true,
    CURLOPT_HTTPHEADER     => ["PRIVATE-TOKEN: $gitlabAccessToken", 'Content-Type: application/json'],
    CURLOPT_POSTFIELDS     => json_encode([
        'title'       => $card['title'],
        'description' => $card['description'] . "\n\nNext Boards card: " . $card['url'],
    ]),
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT        => 3,
]);
$issue  = json_decode((string) curl_exec($ch), true);
$status = curl_getinfo($ch, CURLINFO_RESPONSE_CODE);   // 201 when the issue is created
```

The issue's address is `$issue['web_url']` (GitHub's is `html_url`). On a self-managed GitLab, use your own host instead of
`gitlab.com`.

3. In Next Boards, open **Configuration → Webhooks**, click **Add webhook**, set the relay as
   **Address**, tick "A card moves to another list or board", choose your board under **Which
   boards**, and copy the **signing secret** into the relay.

## Good to know

- GitLab disables a project webhook for a while after four failures in a row, and for good after
  40. The relay answers `200` to events it ignores so that does not happen.
- GitLab sends an issue event on open, close, reopen and update. The relay only acts on `open`.
- Keep tokens and keys out of the web root, or in environment variables.

## Troubleshooting

**GitLab shows 401 under Recent events.** The signing token in the relay does not match. Generate a
new one in the webhook settings and copy it again.

**GitLab shows 502.** Next Boards refused the card. Call `GET /me` with the key: a `401` means the
key is wrong or expired, a `403` names the missing permission.

**The webhook was disabled.** Fix the relay, then send a test request from the webhook settings: a
2xx answer enables it again.

**No issue when a card is moved.** Check the list name, that the webhook covers the board, and the
delivery log in **Configuration → Webhooks**.

## See also

- [GitHub](github.md)
- [Your own code](your-own-code.md)
- [Setting up webhooks](../webhooks/setup.md)
- [Verifying signatures](../webhooks/signatures.md)
- [Endpoint details](../rest-api/endpoint-details.md)
