# Show Next Boards tasks in Google Calendar

Next Boards can put your due dates into Google Calendar. Your Joomla site gives you a private calendar address on the **My Tasks** page, and Google Calendar subscribes to it. Your cards then sit next to your meetings, on your computer and on your phone.

---

## What you get

A calendar in Google Calendar that lists the work assigned to you in Next Boards:

| In Next Boards | In Google Calendar |
|---|---|
| An open card assigned to you with a due date and no time | An all-day event on that day |
| An open card assigned to you with a due time | A 30-minute event at that time |
| An open checklist item assigned to you with a due date | An all-day event on that day |

Each event shows the card title and number, and its description names the board and the list. The event's link opens the card in Next Boards. When the **Clients** app is on and you may see clients, your open client follow-ups are in the feed too.

The calendar is read-only. You change a due date in Next Boards, not in Google Calendar. Completed and archived cards drop out of the feed.

---

## Before you start

- **My Tasks** must be switched on under **Configuration → Apps** (it is on by default).
- Your Joomla site must be reachable from the internet. Google's servers fetch the address, so a site on your own computer or on a company network that Google cannot reach will not work.
- You need a computer. Google only lets you add a calendar by address in the web version, not in the phone app.

---

## Step 1: Get your calendar address

1. In Next Boards, open **Work → My Tasks**.
2. Click **Calendar feed**.
3. Click **Switch on**. Your **Calendar address** appears.
4. Copy the address.

---

## Step 2: Subscribe in Google Calendar

1. Open [Google Calendar](https://calendar.google.com) in a browser on your computer.
2. On the left, next to **Other calendars**, click **+** and choose **From URL**.
3. Paste your calendar address.
4. Click **Add calendar**.

The new calendar appears under **Other calendars**. Its name is your site's name followed by "My Tasks". You can rename it and give it a colour in its settings in Google Calendar.

On your phone, the Google Calendar app shows the new calendar once it has synced. If it does not appear, open the app's settings, tap the calendar and check that **Sync** is on.

Do not download the address as a file and import it into Google Calendar. An imported file is a one-off copy that never updates.

---

## Step 3: Plan inside Next Boards too

Google Calendar only shows your dates. To move them, use Next Boards:

- The board's **Calendar** view shows every card of a board on its due date. Drag a card to another day to change its due date. See [List, Calendar and Roadmap views](../features/views.md).
- The **Planner** lets you block time in your own week for a card. See [Planner](../features/planner.md).

---

## Good to know

- **Google decides when it refreshes.** Google fetches subscribed calendars on its own schedule and does not publish it. It is usually every few hours and can take up to a day. Next Boards answers with the current data every time, so the delay is only on Google's side.
- **Times follow your Google Calendar time zone.** A timed due date is sent as an exact moment, so Google shows it in your calendar's time zone. A due date without a time stays on its day.
- **Anyone with the address can read it**, without signing in. Keep it to yourself. If it was shared by mistake, click **New address** in the **Calendar feed** dialog: the old address stops working at once, and you subscribe again with the new one.
- **Switch off** closes the feed. Google then keeps the last copy it fetched until you remove the calendar.
- The feed lists up to 1,000 cards and 1,000 checklist items.

---

## Troubleshooting

**Google Calendar says it could not fetch the calendar.**
Open the address in a private browser window. If you see "Not found", the address is no longer valid: you clicked **New address** or **Switch off**, your account was blocked, or the site's secret in Joomla's configuration changed. Copy the current address from the **Calendar feed** dialog and subscribe again. If the page does not load at all, your site is not reachable from the internet.

**A new due date does not show up.**
Wait for Google's next refresh, which can take hours. Removing the calendar and adding it again often fetches it at once. Also check the card is assigned to you and not completed.

**The calendar is empty.**
The feed only has cards assigned to you that have a due date. Cards you only watch or created are not in it. Cards on boards you can no longer open are left out.

**Events are an hour off.**
Check the time zone in Google Calendar's settings, and your time zone in your Joomla profile. See [Time zones](../configuration/time-zones.md).

---

## See also

- [My Tasks and the calendar feed](../features/my-tasks.md)
- [Outlook](outlook.md)
- [Apple Calendar](apple-calendar.md)
- [List, Calendar and Roadmap views](../features/views.md)
