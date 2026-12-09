# MCP Server

The MCP Server app lets AI assistants work with your boards. Tools that speak the Model Context Protocol (MCP) connect to your site with an **MCP key**. You can then ask "what is overdue on the Website board?", "turn these meeting notes into cards" or "write this week's status report", and the assistant reads and changes your boards for you.

MCP Server is an app of its own: switch it on in **Configuration → Apps** (it is off on a new site). It works without the other apps. Its tools for time tracking, clients, the Planner and the Inbox show only while those apps are on.

MCP keys work only on the MCP server. The [REST API](../rest-api/getting-started.md) has its own keys, and a key of one kind is refused by the other.

---

## The assistant acts as you

Each MCP key belongs to one person, and the assistant acts as that person:

- It sees only the boards, cards and workspaces that person can see.
- It can do only what that person may do, and only with the tools the key opens. An observer's assistant cannot change a card, and an assistant cannot add someone to a private board its owner cannot.
- Every change it makes is logged in the board's activity under that person's name, followed by **via AI assistant**.
- Automations, notifications and due reminders run exactly as if the person had made the change in Next Boards.

Nothing is ever deleted through the assistant. It can archive a card, and the card can be restored from the board's archived items. Every change it makes can also be undone on the **Changes** tab.

## The MCP Server page

Open **Configuration → MCP Server**. Every signed-in user sees it while the app is on, because each person makes their own keys. The page has these tabs:

- **Keys**: your MCP keys, and the server address.
- **Connect**: the set-up for each AI tool.
- **Tools**: every tool the server offers, grouped in toolsets.
- **Settings** and **Health**: for Super Users only (see below).
- **Changes**: what assistants changed with your keys, with **Undo**.

## Make an MCP key

1. On the **Keys** tab, click **New key**.
2. Give it a name that says which assistant uses it, for example "Claude on my laptop".
3. Under **What the assistant may use**, set each toolset to **Off**, **Read** or **Read & write**. **Read** opens the toolset's read tools; **Read & write** opens all of them. Each row shows how many tools it opens. A quick choice sets them all at once:
   - **Read only**: every toolset at **Read**.
   - **Work on cards**: **Cards**, **My work** and **Change history** at **Read & write**, the rest at **Read**.
   - **Everything I may**: every toolset at the highest level you may use.
4. Choose when it expires: in 30 days, in 90 days, in a year, or never.
5. Click **Make key**.

![The New MCP key dialog: a name, the quick choices Read only, Work on cards and Everything I may, and a row per toolset set to Off, Read or Read & write with its tools listed](../images/mcp-key-new@2x.png)

A toolset you cannot use is greyed out with "Not available to you: its app is off, or you lack the permission." For example, the **Time tracking** toolset needs the Time tracking app.

The key is shown **once**. Copy it straight away, together with the ready-made set-up for your AI tool shown under it, then click **I have copied it**. Anyone who has the key can act as you within its toolsets, so keep it as safe as a password.

An MCP key starts with `nbm_`. A person can hold up to 20 live MCP keys.

### Change, switch off or revoke a key

- Click **Edit** to rename a key or change its toolsets. The key itself stays the same, so the assistant keeps working with the new choice.
- To stop a key for a while, click **Edit** and switch off **Switched on**. Switch it on again to use it once more.
- Click **Revoke** to stop it for good. Every assistant that uses it loses access at once. A revoked or expired key stays in the list so you can see what happened; make a new key to connect again.

A key also stops working when its owner's Joomla account is blocked or deleted, and while the MCP Server app is switched off.

## Connect your AI tool

The **Keys** tab shows your site's **MCP server address**:

```text
https://www.example.com/index.php?option=com_nextboards&task=mcp.handle&format=json
```

Your AI tool sends the key with every request in the `Authorization: Bearer nbm_…` header. The **Connect** tab gives a ready-made set-up for the most used AI tools, with your address filled in. Replace the placeholder with your key, or copy the set-up shown when the key is made, which already holds it.

The MCP server needs HTTPS. Plain HTTP only works on a local development site (`localhost` or a `.test` address).

Set-up guides for every AI tool, and ready-made skills that teach an assistant how to work with Next Boards, are on [GitHub](https://github.com/AppWise-ma/Next-Boards).

## What the assistant can do

The **Tools** tab lists every tool, marks the ones that change data, and shows **App off** or **Not for you** next to a tool you cannot use.

![The Tools tab of the MCP Server page: 34 tools in 7 toolsets, each tool marked Read or Changes data](../images/mcp-tools@2x.png)

| Toolset | Read | With Read & write |
| --- | --- | --- |
| Account and search | who you are, your time zone and today's date; search workspaces, boards and cards by name or `#number` | |
| Boards | your workspaces and boards, a whole board with its lists, cards, labels and members, the board templates, activity, board statistics | create a board from a template |
| Cards | a card in full: description, checklists, comments, activity | create, change, move (on the board or to another board), complete and archive a card, comment, add a checklist, tick an item |
| My work | My Tasks, your Inbox, your notifications, the Planner | add to your Inbox |
| Time tracking | your running timer, the Time report | start and stop a timer, log time |
| Clients | the client list, a client's page | add a follow-up |
| Change history | the changes made with your keys | undo one of them |

The server also offers ready-made prompts that many AI tools show as commands: **Daily stand-up**, **Weekly status report**, **Triage my Inbox**, **Plan a sprint** and **Meeting notes to cards**.

## Undo what an assistant changed

![The Changes tab of the MCP Server page listing card, comment and checklist changes made by an assistant, newest first, each with an Undo button](../images/mcp-changes@2x.png)

The **Changes** tab lists everything assistants changed with your MCP keys, newest first. Click **Undo** to put a change back as it was. A card the assistant made is archived, not deleted. Undo is refused when someone has changed the same thing again since, so a later change is never lost.

Changes are kept for 30 days. An assistant can do the same itself: ask it to undo its last change.

## For Super Users

- **Show everyone's**, on the **Keys** and **Changes** tabs, lists the keys and changes of every person on the site. You can revoke any key and undo any change.
- **Settings** sets the limits of the MCP server:
  - **Rate limits per key**: **Requests per minute** (600 by default) and **Changes per minute (write tools)** (120 by default). A key that goes over is refused until the minute is over. 0 = no limit.
  - **Wrong keys**: after 30 wrong keys from one address within 10 minutes (both can be changed), that address is refused for every request, a good key included, until the time is over. It stops anyone guessing keys.
  - **Allowed addresses**: one address or range (CIDR) per line. Empty means any address; others are refused whatever the key.
- **Health** checks the set-up step by step: the app is on, the web server passes the `Authorization` header to PHP (**Check now** sends a test request), the site is served over HTTPS, a key exists, and an assistant has used the server.
- Switching the app off in **Configuration → Apps** stops every assistant at once. Keys are kept and work again when the app is switched back on.
- Only a fingerprint (SHA-256) of each key is stored, never the key itself, so a copy of the database does not give anyone access.
- If the site also runs Next MCP, our central MCP server for Joomla, the Next Boards tools appear there as well, under Next MCP's own keys and roles.

## Troubleshooting

**The assistant says "Missing MCP key" or "Invalid API key".** Check that the whole key was copied (it starts with `nbm_` and has 52 characters) and that it is sent in the `Authorization` header. Some hosts remove that header before it reaches Joomla: the **Health** tab tells you. Then send the key in an `X-NextBoards-Token` header instead.

**"This is a REST API key".** The key starts with `nbk_` and was made for the REST API. Make an MCP key on the MCP Server page.

**"The MCP server is not available".** The MCP Server app is switched off. A Super User can switch it on in **Configuration → Apps**.

**"HTTPS is required".** Use your site's `https://` address in the AI tool.

**"This address may not use the MCP server".** A Super User has set **Allowed addresses** in **Settings**, and the computer the assistant runs on is not in the list.

**"Too many requests".** The key went over its rate limit, or the address sent too many wrong keys. Wait the number of seconds the message gives.

**The assistant cannot find a tool.** The key does not open that toolset, or opens it at **Read** only. Click **Edit** on the key and raise the level.

**The assistant cannot see a board.** It sees what you see. Open the board in Next Boards as yourself: if you cannot open it either, ask a board admin to add you.

## See also

- [Get started with AI](../working-with-ai/getting-started.md)
- [Safety and control](../working-with-ai/safety-and-control.md)
- [AI features](../ai.md)
- [Agent Skills](../agent-skills.md)
