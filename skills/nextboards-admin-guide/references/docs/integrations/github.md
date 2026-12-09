# GitHub and Next Boards

Link GitHub issues and Next Boards cards: a new issue becomes a card on your board, and a card you
move to a "Send to GitHub" list opens an issue. Next Boards for Joomla has no built-in GitHub
connector. You connect the two with a GitHub Action and the Next Boards
[REST API](../rest-api/getting-started.md), and with Next Boards [webhooks](../webhooks/setup.md)
and a small relay script.

## What you can do

- **Issue to card**: every new issue in a repository becomes a card in a list, with a link back.
- **Card to issue**: moving a card to a chosen list opens a GitHub issue with the card's title and
  description, and the card gets a comment with the issue's link.
- **Either way without code**: Zapier, Make and n8n have GitHub steps; see [Zapier](zapier.md),
  [Make](make.md) and [n8n](n8n.md).

## Before you start

- The **REST API** app is on in **Configuration → Apps**. Make a REST API key (`nbk_...`) in
  **Configuration → REST API** with only what is needed under **What the key may do**: `cards:write`
  for issue to card, and `comments:write` for the comment on the card.
- For card to issue: the **Webhooks** app is on, and you may add webhooks.
- In GitHub: admin rights on the repository (to add secrets), and for card to issue a
  fine-grained personal access token with **Issues: Read and write** on that repository.
- The board and list ids: `GET /boards/{id}` lists a board's lists with their ids.

## Issue to card with a GitHub Action

### 1. Store the key as a secret

In the repository, open **Settings → Secrets and variables → Actions**, click **New repository
secret**, name it `NB_KEY` and paste the key.

### 2. Add the workflow

Create `.github/workflows/issue-to-card.yml`:

```yaml
name: Issue to Next Boards card
on:
  issues:
    types: [opened]

jobs:
  card:
    runs-on: ubuntu-latest
    steps:
      - name: Create the card
        env:
          NB_KEY: ${{ secrets.NB_KEY }}
          TITLE: ${{ github.event.issue.title }}
          LINK: ${{ github.event.issue.html_url }}
          ISSUE_ID: ${{ github.event.issue.id }}
        run: |
          jq -n --arg title "$TITLE" --arg link "$LINK" \
            '{board_id: 12, list_id: 40, title: $title, description: ("GitHub issue: " + $link)}' > card.json
          curl --fail-with-body -sS -X POST \
            "https://www.example.com/api/index.php/v1/nextboards/cards" \
            -H "Authorization: Bearer $NB_KEY" \
            -H "Content-Type: application/json" \
            -H "Idempotency-Key: github-issue-$ISSUE_ID" \
            --data @card.json
```

The issue title goes through `env` and `jq`, never straight into the shell script: a title is text
anyone can type, and pasted into `run` it could run commands. The `Idempotency-Key` makes a re-run
of the same job return the first card instead of a second one (for 24 hours).

Open an issue to try it. The job log shows the answer: `201` and the new card.

## Card to issue with a webhook and a relay

The relay receives the Next Boards event, checks its signature, opens the issue and comments on the
card.

### 1. Add a list

On your board, add a list named **Send to GitHub**. A card moved there opens an issue.

### 2. Add the relay

Save this as `nb-to-github.php` on a web host with HTTPS and fill in the values at the top.

```php
<?php
$secret      = 'whsec_...';                                // Next Boards signing secret
$githubToken = 'github_pat_...';                           // Issues: Read and write
$repo        = 'your-org/your-repo';
$nbBase      = 'https://www.example.com/api/index.php/v1/nextboards';
$nbKey       = 'nbk_...';                                  // comments:write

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

function post_json(string $url, array $headers, array $data): array
{
    $ch = curl_init($url);
    curl_setopt_array($ch, [
        CURLOPT_POST           => true,
        CURLOPT_HTTPHEADER     => array_merge(['Content-Type: application/json'], $headers),
        CURLOPT_POSTFIELDS     => json_encode($data),
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_TIMEOUT        => 2,
    ]);
    $out = json_decode((string) curl_exec($ch), true);
    return [curl_getinfo($ch, CURLINFO_RESPONSE_CODE), $out];
}

$body = file_get_contents('php://input');
if (!nb_verified($secret, $body)) {
    http_response_code(401);
    exit;
}

$event   = json_decode($body, true);
$card    = $event['data']['card'] ?? null;
$details = $event['data']['details'] ?? [];
if ($event['type'] !== 'card.moved' || !$card
    || ($details['to_stage_title'] ?? '') !== 'Send to GitHub'
    || ($details['from_stage'] ?? 0) === ($details['to_stage'] ?? 0)) {
    http_response_code(200);        // not for us
    exit;
}

// One issue per event, even if the event is delivered again.
$marker = sys_get_temp_dir() . '/nb-github-' . preg_replace('/\W/', '', $event['id']);
if (!@mkdir($marker)) {
    http_response_code(200);
    exit;
}

[$status, $issue] = post_json("https://api.github.com/repos/$repo/issues", [
    "Authorization: Bearer $githubToken",
    'Accept: application/vnd.github+json',
    'X-GitHub-Api-Version: 2022-11-28',
    'User-Agent: nextboards-relay',
], ['title' => $card['title'], 'body' => $card['description'] . "\n\nNext Boards card: " . $card['url']]);

if ($status !== 201) {
    rmdir($marker);                 // let Next Boards try again
    http_response_code(502);
    exit;
}

post_json("$nbBase/cards/{$card['id']}/comments", ["Authorization: Bearer $nbKey"],
    ['body' => 'GitHub issue: ' . $issue['html_url']]);
http_response_code(200);
```

### 3. Point a Next Boards webhook at the relay

1. In **Configuration → Webhooks**, click **Add webhook**.
2. **Address**: the relay. **Events to send**: "A card moves to another list or board". **Which
   boards**: **Some boards**, your board.
3. Click **Add webhook**, copy the **signing secret** into `$secret` and click **I have copied it**.
4. Move a card to **Send to GitHub**.

## Good to know

- `card.moved` also fires when a card changes place inside a list; the relay ignores it.
- The marker folder stops a retry from opening a second issue. It lives in the server's temporary
  folder; use a database if your host empties that often.
- The Next Boards comment needs the Comments app.
- The card's comment and the issue are written as the key's owner and the token's owner.

## Troubleshooting

**The Action fails with 401 `INVALID_KEY`.** The `NB_KEY` secret is wrong, revoked or expired, or the
host drops the `Authorization` header (send `X-NextBoards-Token` instead).

**The Action fails with 403 `IP_NOT_ALLOWED`.** **Allowed addresses** is set, and GitHub's runners use
many addresses. Leave it empty, or run the job on a self-hosted runner whose address you allow.

**The delivery log shows 502.** GitHub refused the issue. Check the token has **Issues: Read and
write** on that repository and has not expired.

**No issue when a card is moved.** The list name must be exactly **Send to GitHub**, and the webhook
must cover that board.

## See also

- [GitLab](gitlab.md)
- [Your own code](your-own-code.md)
- [Setting up webhooks](../webhooks/setup.md)
- [Verifying signatures](../webhooks/signatures.md)
- [Worked example & advice](../rest-api/best-practices.md)
