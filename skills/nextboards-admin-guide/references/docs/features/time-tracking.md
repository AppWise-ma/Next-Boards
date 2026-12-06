# Time tracking

The Time tracking app records how long work takes. Start a timer on a card or log time by hand, compare it with the card's estimate, and read the hours, billable hours and amounts in the **Time** report.

Time tracking is an app of its own: switch it on in **Configuration → Apps** (it is off on a new site). It works without the other apps. With **Clients** on as well, a client's hourly rate is used for the time logged on its boards, and the report can be grouped by client.

---

## On a card

With the app on, the card window has a **Time** section:

- **Start timer** starts a timer on the card. You have one timer at a time: starting another one stops the first. While it runs, a red chip with the time shows in the header of every page; click it to open the card, or its stop button to stop it.
- **Log time** adds time by hand: the day and the start time, how long (`1:30`, `1h 30m`, `90m` or `1.5h`), a note, and whether it is **Billable**.
- **Estimate** takes the same kind of duration. A bar shows the time logged against it, and turns red when the card runs over.
- The list below shows who logged what and when. You can change or delete your own entries; a board admin can change anyone's.

On the board, a card with logged time shows a clock badge with the total, red when it is over its estimate.

Board members log time; observers see it. Time is not logged on archived cards, card templates or Inbox cards. A timer left running for more than a day is closed at 24 hours by the daily clean-up task and marked not billable, so nobody bills a forgotten timer by accident.

---

## Hourly rates and money

Amounts are only shown to people with the **See amounts and set hourly rates** capability (**Configuration → Site permissions**, **Time tracking**). They open **Hourly rates** on the Time report to set:

| Setting | Use |
|---|---|
| **Currency** | The ISO code amounts are shown in: `EUR`, `SEK`, `USD`… |
| **Default hourly rate** | For people without a rate of their own. |
| **Rates per person** | Each person's own rate. |

The rate of a new entry is, in this order: the hourly rate of the board's client (Clients app on), the person's own rate, the default rate. It is copied onto the entry when the entry is made, so changing a rate later never changes time already logged.

---

## The Time report

**Overview → Time** (or the **Time** tab next to **Overview** on the Reports page) shows the time logged between two days:

- **Group by** day, person, board, client (Clients app on) or card, with hours, billable hours and, for rate managers, amounts.
- **Billable** narrows it to billable or not billable time.
- The entries below link to their cards.
- **Export CSV** downloads the same entries, with the amounts for rate managers.

What you see: your own time, plus everyone's on the boards you administer. People with **See everyone's time** see everyone's time on every board they can open.
