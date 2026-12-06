# Clients

The Clients app is a light client directory. Keep each customer's details and people in one place, link their boards to them, and plan follow-ups with reminders. It is not a sales pipeline; for deals in stages, use a board with custom fields.

Clients is an app of its own: switch it on in **Configuration → Apps** (it is off on a new site). It works without the other apps. With **Time tracking** on as well, a client page shows the hours and amounts logged on the client's boards. With **Client review** on, it lists the client's design reviews.

---

## Who sees the clients

Two capabilities on **Configuration → Site permissions** decide it:

| Capability | Allows |
|---|---|
| **See the client directory** | Open **Work → Clients**, add follow-ups, and link a board you administer to a client. |
| **Add and edit clients** | Create, edit, archive and delete clients and their contacts. Includes seeing them. |

Super Users have both. A client's hourly rate is money: only people with **See amounts and set hourly rates** (Time tracking) see it or change it.

---

## The client page

**Work → Clients** lists the clients as cards, with their number of boards, their open follow-ups and the next follow-up day. A follow-up that is overdue shows in red. Click a client to open its page:

| Tab | Holds |
|---|---|
| **Overview** | Company, e-mail, phone, website and notes; the open follow-ups; the hours this month and in all (Time tracking on); the design reviews (Client review on). |
| **Boards** | The boards linked to the client that you can open. |
| **Follow-ups** | Every follow-up, open first. |
| **Contacts** | The client's people, with a role, an e-mail and a phone. One of them can be the **Main contact**. |

**Archive** in the client's menu hides it from the list without deleting anything. **Delete** is only possible once no board is linked to the client; its contacts and follow-ups go with it, while its reviews and logged time stay.

---

## Linking a board to a client

Open the board, then **… → Settings → General**, and choose the client under **Client**. The board bar then shows the client's name; a click on it opens the client page. Only a board admin who may see the clients can change the link.

---

## Follow-ups

A follow-up is something to do with a client: "Call about the quote", "Send the invoice". Click **Add follow-up**, write what to do, and choose a day, with a time if you like. The follow-up is yours unless it already has another owner.

- Your open follow-ups also show on **My Tasks**, under **Assigned**, as **Client follow-ups**.
- When a follow-up falls due, its owner gets a **A client follow-up of yours is due** notification, in the app and by e-mail, through the reminders scheduled task (**NextBoards - Due reminders**). Each one is reminded once; changing its day arms the reminder again.
- Tick it when it is done.
