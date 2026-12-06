#!/usr/bin/env python3
"""Turn a CSV export of another tool (Asana, Jira, Monday.com, GitHub Projects, a spreadsheet)
into a Next Boards cards CSV, to import with Board settings > Import / Export > Import CSV.

The columns are matched with a mapping: one of the presets below, or a JSON file of your own.

Usage:
    python csv_to_nextboards.py export.csv -o cards.csv --preset asana
    python csv_to_nextboards.py export.csv -o cards.csv --map mapping.json
    python csv_to_nextboards.py export.csv --show-columns

A mapping (JSON) says which source column feeds each Next Boards column. Each value is a column
name, or a list of names (the first non-empty one wins); "labels" may join several columns:
{
  "title": "Name",
  "description": ["Notes", "Description"],
  "stage": "Section/Column",
  "priority": "Priority",
  "start_date": "Start Date",
  "due_date": "Due Date",
  "completed": "Completed At",
  "labels": ["Tags", "Projects"],
  "assignees": "Assignee Email",
  "priority_values": {"P1": "urgent", "P2": "high", "P3": "medium", "P4": "low"},
  "stage_values": {"To Do": "To do"},
  "user_values": {"jane@example.com": "jane"},
  "split": {"labels": ",", "assignees": ","},
  "done_values": ["Done", "Closed", "Resolved"],
  "fields": {"Story Points": "Story points"}
}
- completed: any non-empty value counts as done, unless done_values is given (then only those).
- fields: source column -> name of a custom field on the target board (becomes field:<name>).
- Dates are read in many formats (2026-12-24, 12/24/2026, 24.12.2026, 2026-12-24T10:00:00Z, ...)
  and written as YYYY-MM-DD; use --day-first for 24/12/2026 style dates.
- Rows are split into files of at most 2,000 rows (the import limit): cards.csv, cards-2.csv, ...
Standard library only.
"""
import argparse
import csv
import json
import re
import sys
from datetime import datetime

PRESETS = {
    # Asana: project > Export/Print > CSV
    "asana": {
        "title": "Name", "description": "Notes", "stage": "Section/Column",
        "start_date": "Start Date", "due_date": "Due Date", "completed": "Completed At",
        "labels": ["Tags"], "assignees": "Assignee Email",
        "split": {"labels": ",", "assignees": ","},
    },
    # Jira: Filters > Export > Export CSV (all fields or current fields)
    "jira": {
        "title": "Summary", "description": "Description", "stage": "Status", "priority": "Priority",
        "start_date": ["Start date", "Custom field (Start date)"], "due_date": "Due date",
        "completed": "Resolution", "labels": ["Labels", "Issue Type", "Component/s"], "assignees": "Assignee",
        "priority_values": {"Highest": "urgent", "Blocker": "urgent", "Critical": "urgent", "High": "high", "Major": "high",
                            "Medium": "medium", "Low": "low", "Minor": "low", "Lowest": "low", "Trivial": "low"},
        "split": {"labels": " "},
        "fields": {"Custom field (Story Points)": "Story points"},
    },
    # Monday.com: board menu > Export board to Excel, saved as CSV (delete the title rows above the header first)
    "monday": {
        "title": "Name", "description": ["Notes", "Text"], "stage": ["Status", "Group"], "priority": "Priority",
        "start_date": ["Timeline - Start", "Start"], "due_date": ["Due date", "Date", "Timeline - End"],
        "labels": ["Tags", "Label"], "assignees": ["Owner", "Person"],
        "priority_values": {"Critical": "urgent", "Critical ⚠️": "urgent", "High": "high", "Medium": "medium", "Low": "low"},
        "done_values": ["Done"], "completed": "Status",
        "split": {"labels": ",", "assignees": ","},
    },
    # GitHub Projects: table view > ... > Export view data (CSV)
    "github": {
        "title": "Title", "description": "Body", "stage": "Status", "priority": "Priority",
        "start_date": "Start date", "due_date": ["Target date", "End date"],
        "labels": ["Labels", "Milestone"], "assignees": "Assignees",
        "priority_values": {"P0": "urgent", "P1": "high", "P2": "medium", "P3": "low", "Urgent": "urgent", "High": "high", "Medium": "medium", "Low": "low"},
        "done_values": ["Done", "Closed"], "completed": "Status",
        "split": {"labels": ",", "assignees": ","},
    },
    # ClickUp: Export view > CSV
    "clickup": {
        "title": "Task Name", "description": "Task Content", "stage": "Status", "priority": "Priority",
        "start_date": "Start Date", "due_date": "Due Date", "labels": ["Tags", "List Name"], "assignees": "Assignees",
        "priority_values": {"urgent": "urgent", "high": "high", "normal": "medium", "low": "low", "1": "urgent", "2": "high", "3": "medium", "4": "low"},
        "done_values": ["complete", "closed", "done"], "completed": "Status",
        "split": {"labels": ",", "assignees": ","},
    },
}

OUT_COLUMNS = ["title", "stage", "description", "priority", "start_date", "due_date", "completed", "labels", "assignees"]
NB_PRIORITIES = {"", "low", "medium", "high", "urgent"}
MAX_ROWS = 2000
DATE_FORMATS = ["%Y-%m-%d", "%Y/%m/%d", "%m/%d/%Y", "%m/%d/%y", "%d.%m.%Y", "%d %b %Y", "%b %d, %Y", "%d %B %Y", "%B %d, %Y",
                "%d/%b/%y", "%d/%b/%y %I:%M %p", "%Y-%m-%d %H:%M", "%Y-%m-%d %H:%M:%S", "%m/%d/%Y %H:%M", "%m/%d/%Y %I:%M %p"]


def read_csv(path):
    raw = open(path, "rb").read()
    text = raw.decode("utf-8-sig", errors="replace")
    dialect = csv.Sniffer().sniff(text[:4096], delimiters=",;\t") if text else csv.excel
    rows = list(csv.reader(text.splitlines(), dialect))
    if not rows:
        return [], []
    header = [h.strip() for h in rows[0]]
    # Duplicate headers (Jira repeats "Labels", "Sprint", ...): join their values.
    records = []
    for row in rows[1:]:
        rec = {}
        for name, value in zip(header, row):
            value = value.strip()
            rec[name] = (rec[name] + "," + value) if rec.get(name) and value else (rec.get(name) or value)
        records.append(rec)
    return list(dict.fromkeys(header)), records


def pick(rec, spec):
    for name in [spec] if isinstance(spec, str) else (spec or []):
        if rec.get(name):
            return rec[name]
    return ""


def to_day(value, day_first):
    value = (value or "").strip()
    if not value:
        return ""
    if re.match(r"^\d{4}-\d{2}-\d{2}", value):
        return value[:10]
    formats = DATE_FORMATS
    if day_first:
        formats = [f.replace("%m/%d", "%d/%m") for f in formats]
    for fmt in formats:
        try:
            return datetime.strptime(value, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00")).strftime("%Y-%m-%d")
    except ValueError:
        return None


def convert(records, m, day_first):
    out, problems = [], []
    field_cols = m.get("fields") or {}
    split = m.get("split") or {}
    for n, rec in enumerate(records, start=2):
        title = pick(rec, m.get("title"))
        if not title:
            continue
        row = {"title": title[:512]}
        row["description"] = pick(rec, m.get("description"))
        stage = pick(rec, m.get("stage"))
        row["stage"] = (m.get("stage_values") or {}).get(stage, stage)
        prio = pick(rec, m.get("priority"))
        prio = (m.get("priority_values") or {}).get(prio, prio).strip().lower()
        if prio not in NB_PRIORITIES:
            problems.append(f"row {n}: priority '{prio}' has no Next Boards match; left empty (add it to priority_values)")
            prio = ""
        row["priority"] = prio
        for key in ("start_date", "due_date"):
            value = pick(rec, m.get(key))
            day = to_day(value, day_first)
            if day is None:
                problems.append(f"row {n}: {key} '{value}' cannot be read; left empty")
                day = ""
            row[key] = day
        done = pick(rec, m.get("completed"))
        done_values = m.get("done_values")
        row["completed"] = "1" if (done and (not done_values or done in done_values)) else ""
        labels = []
        for col in [m["labels"]] if isinstance(m.get("labels"), str) else (m.get("labels") or []):
            sep = split.get("labels", ",")
            labels += [p.strip() for p in (rec.get(col) or "").split(sep) if p.strip()]
        row["labels"] = ";".join(dict.fromkeys(l.replace(";", ",") for l in labels))
        people = []
        sep = split.get("assignees", ",")
        for p in [x.strip() for x in pick(rec, m.get("assignees")).split(sep) if x.strip()]:
            people.append((m.get("user_values") or {}).get(p, p))
        row["assignees"] = ";".join(people)
        for src, name in field_cols.items():
            row["field:" + name] = rec.get(src, "")
        out.append(row)
    return out, problems


def write(rows, path, columns):
    with open(path, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=columns, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in columns})


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("source")
    ap.add_argument("-o", "--output")
    ap.add_argument("--preset", choices=sorted(PRESETS))
    ap.add_argument("--map", help="JSON mapping file (overrides the preset key by key)")
    ap.add_argument("--day-first", action="store_true", help="read 03/04/2026 as 3 April")
    ap.add_argument("--show-columns", action="store_true", help="list the source columns and a sample row, then stop")
    a = ap.parse_args()

    header, records = read_csv(a.source)
    if a.show_columns:
        print(f"{len(records)} rows. Columns:")
        sample = records[0] if records else {}
        for h in header:
            print(f"  {h!r}: {sample.get(h, '')[:60]!r}")
        return
    if not a.output:
        ap.error("-o/--output is required")
    mapping = dict(PRESETS.get(a.preset, {}))
    if a.map:
        with open(a.map, encoding="utf-8") as fh:
            mapping.update(json.load(fh))
    if not mapping.get("title"):
        ap.error("no mapping: use --preset or --map (run --show-columns to see the source columns)")
    missing = [mapping["title"]] if isinstance(mapping["title"], str) and mapping["title"] not in header else []
    if missing:
        sys.exit(f"The title column {missing[0]!r} is not in the file. Columns: {header}")

    rows, problems = convert(records, mapping, a.day_first)
    columns = OUT_COLUMNS + ["field:" + n for n in (mapping.get("fields") or {}).values()]
    base = a.output[:-4] if a.output.lower().endswith(".csv") else a.output
    files = []
    for i in range(0, max(len(rows), 1), MAX_ROWS):
        path = a.output if i == 0 else f"{base}-{i // MAX_ROWS + 1}.csv"
        write(rows[i:i + MAX_ROWS], path, columns)
        files.append(path)

    stages = sorted({r["stage"] for r in rows if r["stage"]})
    labels = sorted({l for r in rows for l in r["labels"].split(";") if l})
    people = sorted({p for r in rows for p in r["assignees"].split(";") if p})
    print(f"Wrote {len(rows)} cards to {', '.join(files)}")
    print(f"Lists ({len(stages)}): {', '.join(stages) or '-'}")
    print(f"Labels ({len(labels)}): {', '.join(labels[:40]) or '-'}{' ...' if len(labels) > 40 else ''}")
    print(f"Assignees ({len(people)}): {', '.join(people[:40]) or '-'}  <- must be Joomla usernames of board members")
    for p in problems[:50]:
        print("NOTE:", p)
    if len(problems) > 50:
        print(f"NOTE: ... and {len(problems) - 50} more")


if __name__ == "__main__":
    main()
