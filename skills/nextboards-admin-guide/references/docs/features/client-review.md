# Client review

The Client review app lets you show a card's designs to a client, outside your team. The client opens a private link, sees the design (images, PDF files or a Figma link), approves it or asks for changes, and writes to you. They need no account. Every version and every message stays with the card.

Client review is an app of its own: switch it on in **Configuration → Apps** (it is off on a new site). It needs the **Attachments** app. It works without the other apps; with **Clients** on as well, a review takes the board's client and shows on the client's page.

---

## Asking for a review

1. Attach the designs to the card, or have a Figma link ready.
2. In the card window, under **Client review**, click **Ask the client to review**.
3. Choose what the client sees: the card's files (images are chosen already) and, if you like, a **Figma link**. In Figma, use **Share → Copy link** and let anyone with the link view the file.
4. Write a note for the client, and choose who can open the review:
   - **Anyone with the link (no account needed)**: the link is the key.
   - **Only people I choose, signed in to this site**: name the people; they sign in first. Contacts of the client who are linked to an account can open it too.
5. Fill in the client contact and their e-mail, choose how long the link works, and click **Create the review link**. The link is copied: paste it into your e-mail or chat, or use **E-mail the link**.

**See what the client sees** opens the review page as the client sees it.

---

## What the client does

The review page shows the design of the newest version with your note. The client can:

- click **Approve the design**, with an optional note, or
- click **Ask for changes** and write what to change,
- write to you in the **Conversation** at any time.

A guest gives their name once (and an e-mail if they like); the browser remembers it for the next time.

On your side, the card shows a badge (**Awaiting review**, **Changes requested**, **Approved**), the card's activity records the decision, and the review's author, the card's watchers and its members get a notification.

---

## New versions

After the changes, click **Send a new version**, choose the new files or Figma link and write a note. The review opens again, and the client sees the new version next to the earlier ones. Only the newest version can be approved or sent back.

---

## Automation

Two events start rules in **Automation**: **A client approves the design** and **A client asks for changes**. For example: when a client asks for changes, move the card back to **In progress** and assign the designer; when they approve, move it to **Done**.

---

## Managing the link

In the review's **…** menu:

| Action | What it does |
|---|---|
| **Review settings** | Change the title, who may open it, the contact and how long the link works. |
| **New link (the old one stops working)** | Makes a new link; the old one shows "This review link does not work". It also switches a link back on. |
| **Switch the link off** | Nobody can open the review until you make a new link. |
| **Close the review** | The client can still read it, but no longer decides or writes. **Reopen the review** undoes it. |
| **Delete** | Deletes the review with its versions and conversation (its author or a board admin). The files stay on the card. |

A file shown in a review that is still open cannot be deleted from the card; close the review first. Deleting the card deletes its reviews.

---

## Security

- The link holds a long random key. It is not stored: only a fingerprint of it is, so even a copy of the database opens no review.
- The page only serves the files of that review, never another file of the card or the board.
- Wrong links and messages are limited per address, against guessing and spam.
- The review page tells search engines not to index it.
- If your site sends a `Content-Security-Policy` header, allow `https://www.figma.com` in `frame-src` for the Figma frame to show.
