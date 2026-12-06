#!/usr/bin/env python3
"""Convert a Trello board export (Menu > Print, export and share > Export as JSON) into a
Next Boards board file to import with Boards > More ways to create a board > Import from JSON.

Carries over: lists (open ones, in order), cards (open ones; --include-archived adds archived
cards as completed), descriptions, labels with their colours, start and due dates, "due
complete" as completed, checklists with ticked items and item due dates, comments (with
author and date in the text), custom fields (text, number, date, checkbox, dropdown) and
members as assignees (by username; map Trello usernames to Joomla ones with --users).

Not carried over (Next Boards import files never carry them): attachments, Power-Ups,
automations (Butler), card covers made of images, votes, stickers.

Usage:
    python trello_to_nextboards.py trello.json -o board.json [--users users.json]
                                   [--include-archived] [--title "New title"]

users.json maps Trello usernames to Joomla usernames: {"janedoe12": "jane", "bob": "robert"}.
Members without a mapping keep their Trello username, which is assigned only if a Joomla
user of that name exists.
Standard library only.
"""
import argparse
import json
import sys
from datetime import datetime, timezone

# Trello's named label colours, as close as its palette.
TRELLO_COLORS = {
    "green": "#4bce97", "yellow": "#f5cd47", "orange": "#fea362", "red": "#f87168",
    "purple": "#9f8fef", "blue": "#579dff", "sky": "#6cc3e0", "lime": "#94c748",
    "pink": "#e774bb", "black": "#8590a2",
    "green_dark": "#1f845a", "yellow_dark": "#946f00", "orange_dark": "#c25100", "red_dark": "#c9372c",
    "purple_dark": "#6e5dc6", "blue_dark": "#0c66e4", "sky_dark": "#227d9b", "lime_dark": "#5b7f24",
    "pink_dark": "#ae4787", "black_dark": "#626f86",
    "green_light": "#baf3db", "yellow_light": "#f8e6a0", "orange_light": "#fedec8", "red_light": "#ffd5d2",
    "purple_light": "#dfd8fd", "blue_light": "#cce0ff", "sky_light": "#c6edfb", "lime_light": "#d3f1a7",
    "pink_light": "#fdd0ec", "black_light": "#dcdfe4",
}
FIELD_TYPES = {"text": "text", "number": "number", "date": "date", "checkbox": "checkbox", "list": "dropdown"}


def utc(value):
    """Trello ISO instant -> 'YYYY-MM-DD HH:MM:SS' UTC."""
    if not value:
        return None
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    except ValueError:
        return None


def day(value):
    stamp = utc(value)
    return stamp[:10] if stamp else None


def convert(trello, users, include_archived, title):
    members = {m["id"]: users.get(m.get("username", ""), m.get("username", "")) for m in trello.get("members", [])}
    names = {m["id"]: m.get("fullName") or m.get("username", "") for m in trello.get("members", [])}

    out = {
        "format": "nextboards",
        "version": 1,
        "board": {
            "title": (title or trello.get("name") or "Imported from Trello")[:191],
            "description": trello.get("desc") or None,
            "background": None,
            "background_type": "color",
            "params": {"default_view": "kanban"},
        },
        "labels": [],
        "fields": [],
        "stages": [],
        "cards": [],
    }

    bg = (trello.get("prefs") or {}).get("backgroundColor")
    if isinstance(bg, str) and len(bg) == 7 and bg.startswith("#"):
        out["board"]["background"] = bg

    label_ref = {}
    for i, label in enumerate(trello.get("labels", [])):
        ref = f"l{i + 1}"
        label_ref[label["id"]] = ref
        out["labels"].append({
            "ref": ref,
            "title": (label.get("name") or (label.get("color") or "Label").replace("_", " ").title())[:191],
            "color": TRELLO_COLORS.get(label.get("color") or "", "#cccccc"),
        })

    field_ref, options_of = {}, {}
    for i, field in enumerate(trello.get("customFields", [])):
        kind = FIELD_TYPES.get(field.get("type"))
        if not kind:
            continue
        ref = f"f{i + 1}"
        field_ref[field["id"]] = (ref, kind)
        options = None
        if kind == "dropdown":
            options = [{"id": o["id"], "label": (o.get("value") or {}).get("text", ""), "color": TRELLO_COLORS.get(o.get("color") or "")} for o in field.get("options", [])]
            options_of[field["id"]] = {o["id"] for o in options}
        out["fields"].append({"ref": ref, "name": field.get("name", "Field")[:191], "type": kind, "options": options,
                              "show_on_front": bool((field.get("display") or {}).get("cardFront"))})

    stage_ref = {}
    lists = sorted((l for l in trello.get("lists", []) if not l.get("closed")), key=lambda l: l.get("pos", 0))
    for i, lst in enumerate(lists):
        ref = f"s{i + 1}"
        stage_ref[lst["id"]] = ref
        out["stages"].append({"ref": ref, "title": (lst.get("name") or "List")[:191], "color": None,
                              "wip_limit": (lst.get("softLimit") and int(lst["softLimit"])) or None, "ordering": i})

    checklists = {}
    for cl in trello.get("checklists", []):
        checklists.setdefault(cl["idCard"], []).append(cl)

    comments = {}
    for action in trello.get("actions", []):
        if action.get("type") == "commentCard":
            card_id = ((action.get("data") or {}).get("card") or {}).get("id")
            if card_id:
                comments.setdefault(card_id, []).append(action)

    skipped = 0
    cards = sorted(trello.get("cards", []), key=lambda c: (c.get("idList", ""), c.get("pos", 0)))
    for i, card in enumerate(cards):
        if card.get("idList") not in stage_ref or (card.get("closed") and not include_archived):
            skipped += 1
            continue
        due = utc(card.get("due"))
        row = {
            "ref": f"c{i + 1}",
            "stage_ref": stage_ref[card["idList"]],
            "title": (card.get("name") or "Untitled")[:512],
            "description": card.get("desc") or None,
            "priority": None,
            "start_date": day(card.get("start")),
            "due_date": due,
            "due_has_time": 1 if due else 0,
            "completed": 1 if card.get("dueComplete") or card.get("closed") else 0,
            "cover_color": TRELLO_COLORS.get(((card.get("cover") or {}).get("color")) or ""),
            "is_template": 1 if card.get("isTemplate") else 0,
            "label_refs": [label_ref[l] for l in card.get("idLabels", []) if l in label_ref],
            "fields": {},
            "assignees": [members[m] for m in card.get("idMembers", []) if members.get(m)],
            "checklists": [],
            "comments": [],
            "attachments": [],
        }
        for item in card.get("customFieldItems", []):
            if item.get("idCustomField") not in field_ref:
                continue
            ref, kind = field_ref[item["idCustomField"]]
            value = item.get("value") or {}
            if kind == "dropdown":
                if item.get("idValue") in options_of.get(item["idCustomField"], set()):
                    row["fields"][ref] = item["idValue"]
            elif kind == "checkbox":
                row["fields"][ref] = "1" if value.get("checked") == "true" else ""
            elif kind == "date":
                row["fields"][ref] = day(value.get("date"))
            elif kind == "number":
                row["fields"][ref] = value.get("number")
            else:
                row["fields"][ref] = value.get("text")
        for cl in sorted(checklists.get(card["id"], []), key=lambda c: c.get("pos", 0)):
            row["checklists"].append({
                "title": (cl.get("name") or "Checklist")[:191],
                "items": [{"title": (it.get("name") or "")[:512], "completed": 1 if it.get("state") == "complete" else 0, "due_date": day(it.get("due"))}
                          for it in sorted(cl.get("checkItems", []), key=lambda x: x.get("pos", 0)) if it.get("name")],
            })
        for action in sorted(comments.get(card["id"], []), key=lambda a: a.get("date", "")):
            who = names.get(action.get("idMemberCreator"), (action.get("memberCreator") or {}).get("fullName", "Someone"))
            when = (action.get("date") or "")[:10]
            text = ((action.get("data") or {}).get("text") or "").strip()
            if text:
                row["comments"].append({"body": f"**{who}** ({when}, from Trello):\n\n{text}", "created": utc(action.get("date"))})
        out["cards"].append(row)

    return out, skipped


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("trello_json")
    parser.add_argument("-o", "--output", required=True)
    parser.add_argument("--users", help="JSON file mapping Trello usernames to Joomla usernames")
    parser.add_argument("--include-archived", action="store_true", help="also import archived cards, marked completed")
    parser.add_argument("--title", help="title of the new board")
    args = parser.parse_args()

    with open(args.trello_json, encoding="utf-8") as fh:
        trello = json.load(fh)
    users = {}
    if args.users:
        with open(args.users, encoding="utf-8") as fh:
            users = json.load(fh)

    board, skipped = convert(trello, users, args.include_archived, args.title)
    with open(args.output, "w", encoding="utf-8") as fh:
        json.dump(board, fh, ensure_ascii=False, indent=1)

    print(f"Wrote {args.output}: {len(board['stages'])} lists, {len(board['labels'])} labels, "
          f"{len(board['fields'])} custom fields, {len(board['cards'])} cards ({skipped} archived or orphan cards left out).")
    if len(board["cards"]) > 5000:
        print("WARNING: more than 5,000 cards; Next Boards imports at most 5,000 per board. Split the board.", file=sys.stderr)


if __name__ == "__main__":
    main()
