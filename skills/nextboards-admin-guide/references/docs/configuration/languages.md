# Languages

Next Boards comes in eight languages: English, Arabic, German, Spanish, French, Italian, Dutch and Portuguese (Brazil). Each person sees it in their own Joomla language, and Arabic is laid out from right to left.

---

## Included languages

| Language | Joomla tag | Direction |
|---|---|---|
| English | en-GB | Left to right |
| Arabic | ar-AA | Right to left |
| German | de-DE | Left to right |
| Spanish | es-ES | Left to right |
| French | fr-FR | Left to right |
| Italian | it-IT | Left to right |
| Dutch | nl-NL | Left to right |
| Portuguese (Brazil) | pt-BR | Left to right |

Every part is translated: the app, the administrator menu, the e-mails, the scheduled tasks and the plugins. The installer puts all eight in place, so there is nothing extra to download from Next Boards.

---

## Install the Joomla language first

Next Boards follows Joomla's language, so Joomla needs that language too. Install the language pack under **System → Install → Languages** in the administrator. Without the Joomla pack nobody can choose that language, and Next Boards stays in English.

If you install a Joomla language after Next Boards, there is nothing else to do: the Next Boards files for it are already on the site.

---

## Which language each person sees

For each person, Next Boards uses the language Joomla gives them:

1. The **Backend Language** or **Frontend Language** of their Joomla user account (**Users → the user → Basic Settings**, or their profile on the site), depending on where they open Next Boards.
2. Otherwise the default language of the administrator or the site (**System → Languages**).

To switch, change the language of your user account and reload Next Boards. Two people on the same board can each work in their own language.

---

## E-mails

Notification e-mails, due reminders and the daily digest are written in the recipient's language, not in the language of the person who caused them. A German colleague gets the German e-mail when an Italian colleague assigns them a card.

E-mails to a client about a [client review](../features/client-review.md) use the **Language of the client page** chosen in the review's **Review settings**. **The site's language** uses the site's default language.

---

## Right to left

In Arabic the whole app is mirrored: the sidebar is on the right, lists run from right to left on a board, arrows point the other way, and dragging cards and lists follows the same direction. Text that is written left to right inside it, such as an English card title or an address, keeps its own direction.

---

## Dates and times

Dates and times are written the way the chosen language writes them: the order of day and month, the 12-hour or 24-hour clock, the names of months and weekdays, and the first day of the week. See [Time zones](../configuration/time-zones.md) for which time zone is used.

---

## Change a wording

Every text is a Joomla language string, so you can change any of them without touching the files:

1. Go to **System → Language Overrides**.
2. Pick the language and **Administrator** as the location.
3. Search for the text you want to change, for example "Due soon", and save your own wording.

Reload Next Boards to see it. Overrides survive updates.

---

## Add another language

To add a language that is not included, copy the English files, translate the text between the quotes and keep each key as it is:

| File | Folder |
|---|---|
| com_nextboards.ini, com_nextboards.sys.ini | administrator/language/xx-XX/ |
| plg_task_nextboards.ini and .sys.ini | plugins/task/nextboards/language/xx-XX/ |
| The other plugins' .ini and .sys.ini | plugins/system/nextboardssession/language/xx-XX/, plugins/installer/nextboardsupdate/language/xx-XX/ |

A text you have not translated yet appears in English, so a partly translated language already works.

---

## See also

- [Time zones](../configuration/time-zones.md)
- [Notifications and e-mail](../features/notifications.md)
- [Client review](../features/client-review.md)
