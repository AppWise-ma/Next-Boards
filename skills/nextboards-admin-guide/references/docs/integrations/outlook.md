# Show Next Boards tasks in Outlook

Next Boards can show your due dates in Microsoft Outlook. Your Joomla site gives you a private calendar address on the **My Tasks** page, and Outlook subscribes to it. This works in Outlook on the web, Outlook.com, the new Outlook for Windows and classic Outlook.

---

## What you get

An extra calendar in Outlook with the work assigned to you in Next Boards:

| In Next Boards | In Outlook |
|---|---|
| An open card assigned to you with a due date and no time | An all-day event on that day |
| An open card assigned to you with a due time | A 30-minute event at that time |
| An open checklist item assigned to you with a due date | An all-day event on that day |

Each event carries the card title and number, and its description names the board and the list. The event's link opens the card in Next Boards. When the **Clients** app is on and you may see clients, your open client follow-ups are listed too.

The calendar is read-only. Change dates in Next Boards; completed and archived cards drop out by themselves.

---

## Before you start

- **My Tasks** must be switched on under **Configuration → Apps** (it is on by default).
- Your Joomla site must be reachable from the internet. Outlook on the web and Outlook.com fetch the address from Microsoft's servers.

---

## Step 1: Get your calendar address

1. In Next Boards, open **Work → My Tasks**.
2. Click **Calendar feed**.
3. Click **Switch on**. Your **Calendar address** appears.
4. Copy the address.

---

## Step 2: Subscribe in Outlook

### Outlook on the web, Outlook.com and the new Outlook for Windows

1. Open **Calendar**.
2. Select **Add calendar**.
3. Select **Subscribe from web**.
4. Paste your calendar address, give the calendar a name, and select **Import**.

### Classic Outlook for Windows

1. Open the calendar.
2. On the **Home** tab, select **Add Calendar → From Internet**.
3. Paste your calendar address and select **OK**.
4. Answer **Yes** when Outlook asks whether to add the calendar and subscribe to updates.

If classic Outlook cannot add it, subscribe in Outlook on the web instead. A calendar added there appears in your other Outlook apps on the same account.

Do not download the address as a file and import it. An imported `.ics` file is a one-off copy that never updates.

---

## Step 3: Plan inside Next Boards too

Outlook only shows your dates. To move them, use Next Boards:

- The board's **Calendar** view shows every card of a board on its due date. Drag a card to another day to change its due date. See [List, Calendar and Roadmap views](../features/views.md).
- The **Planner** lets you block time in your own week for a card. See [Planner](../features/planner.md).

---

## Good to know

- **Outlook decides when it refreshes.** Microsoft says subscribed calendars in Outlook.com update about every 3 hours and in Outlook on the web about every 6 hours, and that it can take more than 24 hours. Next Boards answers with the current data every time, so the delay is only on Outlook's side.
- **Times follow your Outlook time zone.** A timed due date is sent as an exact moment; a due date without a time stays on its day.
- **Anyone with the address can read it**, without signing in. If it was shared by mistake, click **New address** in the **Calendar feed** dialog: the old address stops working at once. Then remove the old calendar from Outlook and subscribe again.
- **Switch off** closes the feed. Outlook keeps its last copy until you remove the calendar.
- The feed lists up to 1,000 cards and 1,000 checklist items.

---

## Troubleshooting

**Outlook says it cannot add or verify the calendar.**
Open the address in a private browser window. "Not found" means the address is no longer valid: you clicked **New address** or **Switch off**, your account was blocked, or the site's secret in Joomla's configuration changed. Copy the current address and try again. If the page does not load, your site is not reachable from the internet.

**A change in Next Boards does not show in Outlook.**
Wait for Outlook's next refresh. If nothing changes after a day, remove the calendar and subscribe again.

**The calendar is empty.**
Only open cards assigned to you that have a due date are listed. Cards you watch or created, and cards on boards you can no longer open, are not in the feed.

**Events show at the wrong hour.**
Check the time zone in Outlook and the time zone in your Joomla profile. See [Time zones](../configuration/time-zones.md).

---

## See also

- [My Tasks and the calendar feed](../features/my-tasks.md)
- [Google Calendar](google-calendar.md)
- [Apple Calendar](apple-calendar.md)
- [List, Calendar and Roadmap views](../features/views.md)
