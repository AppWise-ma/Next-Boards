# Show Next Boards tasks in Apple Calendar

Next Boards can show your due dates in Apple Calendar on your Mac, iPhone and iPad. Your Joomla site gives you a private calendar address on the **My Tasks** page, and Apple Calendar subscribes to it.

---

## What you get

A subscribed calendar with the work assigned to you in Next Boards:

| In Next Boards | In Apple Calendar |
|---|---|
| An open card assigned to you with a due date and no time | An all-day event on that day |
| An open card assigned to you with a due time | A 30-minute event at that time |
| An open checklist item assigned to you with a due date | An all-day event on that day |

Each event carries the card title and number, and its notes name the board and the list. The event's link opens the card in Next Boards. When the **Clients** app is on and you may see clients, your open client follow-ups are listed too.

The calendar is read-only. Change dates in Next Boards; completed and archived cards drop out by themselves.

---

## Before you start

- **My Tasks** must be switched on under **Configuration → Apps** (it is on by default).
- The device or service that fetches the calendar must reach your Joomla site. A calendar kept in iCloud is fetched by Apple's servers, so your site must be on the internet.

---

## Step 1: Get your calendar address

1. In Next Boards, open **Work → My Tasks**.
2. Click **Calendar feed**.
3. Click **Switch on**. Your **Calendar address** appears.
4. Copy the address.

---

## Step 2: Subscribe on your Mac

1. Open Calendar.
2. Choose **File → New Calendar Subscription**.
3. Paste your calendar address and click **Subscribe**.
4. Give the calendar a name and a colour.
5. Under **Location**, choose **iCloud** to see the calendar on your other Apple devices too, or **On My Mac** to keep it on this Mac.
6. Under **Auto-refresh**, choose how often Calendar fetches it, then click **OK**.

To change the refresh later, Control-click the calendar in the list, choose **Get Info** and pick another **Auto-refresh** option.

Apple advises subscribing on the Mac when you want the calendar on all your devices: a subscription added on an iPhone or iPad is not passed on to your other devices by iCloud.

## Step 2 (alternative): Subscribe on an iPhone or iPad

1. Open **Settings → Apps → Calendar → Calendar Accounts → Add Account**. On older iOS versions it is **Settings → Calendar → Accounts → Add Account**.
2. Tap **Other**, then **Add Subscribed Calendar**.
3. Paste your calendar address, tap **Next**, then **Save**.

---

## Step 3: Plan inside Next Boards too

Apple Calendar only shows your dates. To move them, use Next Boards:

- The board's **Calendar** view shows every card of a board on its due date. Drag a card to another day to change its due date. See [List, Calendar and Roadmap views](../features/views.md).
- The **Planner** lets you block time in your own week for a card. See [Planner](../features/planner.md).

---

## Good to know

- **The refresh is up to Calendar.** On a Mac you choose it under **Auto-refresh**. Next Boards answers with the current data every time, so a short interval shows changes soon after they happen.
- **Times follow your device's time zone.** A timed due date is sent as an exact moment; a due date without a time stays on its day.
- **Anyone with the address can read it**, without signing in. If it was shared by mistake, click **New address** in the **Calendar feed** dialog: the old address stops working at once. Delete the old subscription and subscribe again.
- **Switch off** closes the feed. Calendar keeps its last copy until you delete the subscription.
- The feed lists up to 1,000 cards and 1,000 checklist items.

---

## Troubleshooting

**Calendar shows an error when it refreshes.**
Open the address in a private browser window. "Not found" means the address is no longer valid: you clicked **New address** or **Switch off**, your account was blocked, or the site's secret in Joomla's configuration changed. Copy the current address and subscribe again.

**The calendar is on my Mac but not on my iPhone.**
The subscription is probably **On My Mac**. Open **Get Info** on the calendar and choose **iCloud** as the location, or subscribe on the iPhone as well.

**A change in Next Boards does not show.**
Choose **View → Refresh Calendars** on the Mac, or set a shorter **Auto-refresh**. Also check the card is assigned to you and not completed.

**Events show at the wrong hour.**
Check the time zone on your device and in your Joomla profile. See [Time zones](../configuration/time-zones.md).

---

## See also

- [My Tasks and the calendar feed](../features/my-tasks.md)
- [Google Calendar](google-calendar.md)
- [Outlook](outlook.md)
- [List, Calendar and Roadmap views](../features/views.md)
