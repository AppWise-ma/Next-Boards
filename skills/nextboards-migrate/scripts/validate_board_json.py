#!/usr/bin/env python3
"""Check a Next Boards board JSON file (format "nextboards", version 1) before importing it.

Checks what the importer in Next Boards enforces or silently drops, so nothing is lost
without notice: format/version, size and count limits, refs that point nowhere, colours,
dates, priorities, custom field values.

Usage:  python validate_board_json.py board.json
Exit code 0 = importable (warnings may be printed), 1 = errors.
Standard library only.
"""
import json
import re
import sys

MAX_BYTES = 5 * 1024 * 1024
LIMITS = {"labels": 200, "stages": 200, "cards": 5000}
PRIORITIES = {None, "", "low", "medium", "high", "urgent"}
GRADIENTS = {"ocean", "sunset", "forest", "grape", "peach", "midnight", "aurora", "citrus"}
FIELD_TYPES = {"text", "number", "date", "checkbox", "dropdown"}
COLOR = re.compile(r"^#[0-9a-fA-F]{6}$")
DAY = re.compile(r"^\d{4}-\d{2}-\d{2}$")
DATETIME = re.compile(r"^\d{4}-\d{2}-\d{2}(?:[T ]\d{2}:\d{2}(?::\d{2}(?:\.\d{1,6})?)?(?:Z|[+-]\d{2}:?\d{2})?)?$")


def main(path: str) -> int:
    errors: list[str] = []
    warnings: list[str] = []

    raw = open(path, "rb").read()
    if len(raw) > MAX_BYTES:
        errors.append(f"The file is {len(raw):,} bytes; the import accepts at most 5 MB.")
    try:
        data = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as e:
        print(f"ERROR: not valid UTF-8 JSON: {e}")
        return 1

    if data.get("format") != "nextboards":
        errors.append('"format" must be "nextboards".')
    if data.get("version") != 1:
        errors.append('"version" must be 1.')
    board = data.get("board")
    if not isinstance(board, dict):
        errors.append('"board" must be an object.')
        board = {}

    for key, limit in LIMITS.items():
        value = data.get(key, [])
        if not isinstance(value, list):
            errors.append(f'"{key}" must be a list.')
        elif len(value) > limit:
            errors.append(f'"{key}" has {len(value)} items; the import accepts at most {limit}.')

    title = str(board.get("title") or "")
    if not title.strip():
        warnings.append("The board has no title; the import names it 'Untitled board' unless a title is typed in the form.")
    if len(title) > 191:
        warnings.append("The board title is longer than 191 characters and will be cut.")
    btype = board.get("background_type", "color")
    bg = board.get("background")
    if btype == "gradient" and bg not in GRADIENTS:
        warnings.append(f'Unknown gradient "{bg}"; the board gets no background. Use one of: {", ".join(sorted(GRADIENTS))}.')
    elif btype != "gradient" and bg is not None and not COLOR.match(str(bg)):
        warnings.append(f'Background "{bg}" is not a #rrggbb colour; the board gets no background.')

    def refs(key: str) -> set[str]:
        out: set[str] = set()
        for i, item in enumerate(data.get(key, []) or []):
            ref = str(item.get("ref", ""))
            if not ref:
                errors.append(f"{key}[{i}] has no ref.")
            elif ref in out:
                errors.append(f'{key}[{i}]: the ref "{ref}" is used twice.')
            out.add(ref)
        return out

    label_refs = refs("labels")
    stage_refs = refs("stages")
    field_refs = refs("fields")

    for i, label in enumerate(data.get("labels", []) or []):
        if not str(label.get("title") or "").strip():
            warnings.append(f"labels[{i}] has no title.")
        if label.get("color") is not None and not COLOR.match(str(label["color"])):
            warnings.append(f'labels[{i}] colour "{label["color"]}" is not #rrggbb; it becomes #cccccc.')

    fields = {}
    for i, field in enumerate(data.get("fields", []) or []):
        fields[str(field.get("ref", ""))] = field
        if field.get("type") not in FIELD_TYPES:
            errors.append(f'fields[{i}] type "{field.get("type")}" must be one of {sorted(FIELD_TYPES)}.')
        if field.get("type") == "dropdown" and not field.get("options"):
            warnings.append(f"fields[{i}] is a dropdown without options.")

    for i, stage in enumerate(data.get("stages", []) or []):
        if not str(stage.get("title") or "").strip():
            warnings.append(f"stages[{i}] has no title; it becomes 'Untitled'.")
        wip = stage.get("wip_limit")
        if wip is not None and (not isinstance(wip, int) or wip < 0):
            errors.append(f"stages[{i}] wip_limit must be a whole number or null.")

    if not stage_refs and data.get("cards"):
        errors.append("There are cards but no lists (stages): every card would be skipped.")

    for i, card in enumerate(data.get("cards", []) or []):
        where = f'cards[{i}] "{str(card.get("title", ""))[:40]}"'
        if str(card.get("stage_ref", "")) not in stage_refs:
            errors.append(f'{where}: stage_ref "{card.get("stage_ref")}" is not a list of this file; the card would be skipped.')
        if not str(card.get("title") or "").strip():
            warnings.append(f"{where}: no title; it becomes 'Untitled'.")
        if len(str(card.get("title") or "")) > 512:
            warnings.append(f"{where}: title longer than 512 characters will be cut.")
        if card.get("priority") not in PRIORITIES:
            warnings.append(f'{where}: priority "{card.get("priority")}" is not low/medium/high/urgent; it is dropped.')
        if card.get("start_date") and not DAY.match(str(card["start_date"])):
            warnings.append(f'{where}: start_date "{card["start_date"]}" is not YYYY-MM-DD; it is dropped.')
        due = card.get("due_date")
        if due:
            if not DATETIME.match(str(due)):
                warnings.append(f'{where}: due_date "{due}" cannot be read; it is dropped.')
            elif card.get("due_has_time") in (1, True) and DAY.match(str(due)):
                warnings.append(f"{where}: due_has_time is 1 but due_date has no time; it reads as midnight UTC.")
        for ref in card.get("label_refs", []) or []:
            if str(ref) not in label_refs:
                warnings.append(f'{where}: label_ref "{ref}" is not a label of this file; it is ignored.')
        for ref, value in (card.get("fields") or {}).items():
            field = fields.get(str(ref))
            if field is None:
                warnings.append(f'{where}: field "{ref}" is not a field of this file; the value is ignored.')
                continue
            kind = field.get("type")
            text = "" if value is None else str(value)
            if kind == "date" and text and not DAY.match(text):
                warnings.append(f'{where}: date field "{field.get("name")}" value "{text}" is not YYYY-MM-DD.')
            if kind == "number" and text:
                try:
                    float(text)
                except ValueError:
                    warnings.append(f'{where}: number field "{field.get("name")}" value "{text}" is not a number.')
            if kind == "dropdown" and text and text not in {str(o.get("id")) for o in field.get("options") or []}:
                warnings.append(f'{where}: dropdown "{field.get("name")}" value "{text}" is not an option id.')
        for c, checklist in enumerate(card.get("checklists", []) or []):
            for n, item in enumerate(checklist.get("items", []) or []):
                if not str(item.get("title") or "").strip():
                    warnings.append(f"{where}: checklist {c} item {n} has no title; it is skipped.")
                if item.get("due_date") and not DAY.match(str(item["due_date"])):
                    warnings.append(f"{where}: checklist {c} item {n} due_date is not YYYY-MM-DD; it is dropped.")
        if card.get("attachments"):
            warnings.append(f"{where}: attachments do not travel in an import file; add them by hand afterwards.")

    counts = ", ".join(f"{len(data.get(k, []) or [])} {k}" for k in ("stages", "labels", "fields", "cards"))
    print(f"{path}: {counts}")
    for w in warnings[:200]:
        print(f"WARNING: {w}")
    if len(warnings) > 200:
        print(f"... and {len(warnings) - 200} more warnings")
    for e in errors:
        print(f"ERROR: {e}")
    print("OK: ready to import." if not errors else f"{len(errors)} error(s): fix them before importing.")
    return 1 if errors else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
