"""Checks mods-catalogue.txt the way the launcher reads it, so a broken edit never reaches
players. Run: python3 tools/check.py mods-catalogue.txt [the previous version of the file]

The launcher ignores a mod block that lacks a name, an ID or a download, and offers a fetched
list only while its revision is not behind the one it was built with. This refuses both, and
everything else a launcher would show wrongly."""

import re
import sys

HEADINGS = {"UI", "Visual", "Custom Civ", "Extension", "New Feature", "Map", "Fun"}
ID = re.compile(r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$")
GITHUB = re.compile(r"^https://github\.com/[^/?#]+/[^/?#]+/?$")


def read(text):
    head, mods, current = {}, [], None
    for number, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("[") and line.endswith("]"):
            current = {"key": line[1:-1].strip(), "line": number}
            mods.append(current)
            continue
        if "=" not in line:
            raise SystemExit(f"line {number}: not `name = value`: {raw}")
        name, value = (part.strip() for part in line.split("=", 1))
        (current if current is not None else head)[name] = value
    return head, mods


def number(head, name):
    try:
        return int(head.get(name, ""))
    except ValueError:
        raise SystemExit(f"`{name} = ` must be a whole number, at the top of the file")


def main():
    text = open(sys.argv[1], encoding="utf-8").read()
    head, mods = read(text)
    problems = []
    if number(head, "format") != 1:
        problems.append("`format` must stay 1: launchers out there read format 1 only")
    revision = number(head, "revision")
    keys, ids = set(), set()
    for mod in mods:
        where = f"[{mod['key']}] (line {mod['line']})"
        for needed in ("name", "by", "id", "download"):
            if not mod.get(needed):
                problems.append(f"{where}: no `{needed}`")
        if mod["key"] in keys:
            problems.append(f"{where}: the key is used twice")
        keys.add(mod["key"])
        mod_id = mod.get("id", "")
        if mod_id and not ID.match(mod_id.lower()):
            problems.append(f"{where}: `id` is not a mod ID like 9c03c26b-fbfa-4acd-8588-159efdb858c6")
        if mod_id.lower() in ids:
            problems.append(f"{where}: the same `id` as another mod")
        ids.add(mod_id.lower())
        download = mod.get("download", "")
        if download and not download.startswith("https://"):
            problems.append(f"{where}: `download` must start with https://")
        tags = [tag.strip() for tag in mod.get("tags", "").split(",") if tag.strip()]
        if not tags or tags[0] not in HEADINGS:
            problems.append(f"{where}: the first tag is the heading, one of {sorted(HEADINGS)}")
        changes = mod.get("changes", "")
        if changes and not changes.startswith("https://"):
            problems.append(f"{where}: `changes` must start with https://")
        if not changes and not GITHUB.match(download):
            problems.append(f"{where}: not on GitHub, so `changes` must name the page of its "
                            "changes - its CivFanatics thread")
    if not mods:
        problems.append("no mods")
    if len(sys.argv) > 2:
        before, _ = read(open(sys.argv[2], encoding="utf-8").read())
        if open(sys.argv[2], encoding="utf-8").read() != text and revision <= number(before, "revision"):
            problems.append(f"raise `revision` above {number(before, 'revision')}: launchers "
                            "keep the list they have until it is higher")
    for problem in problems:
        print(f"::error file={sys.argv[1]}::{problem}")
    if problems:
        sys.exit(1)
    print(f"mods-catalogue.txt: revision {revision}, {len(mods)} mods, all as the launcher needs")


if __name__ == "__main__":
    main()
