#!/usr/bin/env python3
"""Find first names on an email list that would look wrong after "Hey".

  names.py LIST.csv [--column "First name"] [--out fixes.csv]

Writes a new file of suggested fixes. It never changes your list.
FIX = safe to change. ASK = a person should look. Everything else is left alone.
Plain Python 3.9+, nothing to install, nothing leaves the computer.
"""
import argparse
import csv
import io
import re
import sys
import unicodedata
from pathlib import Path

def read_text(path):
    """a file saved by Excel, Google Sheets or anything else, or a plain message"""
    try:
        raw = Path(path).expanduser().read_bytes()
    except OSError:
        sys.exit(f"STOPPED: I can't open {path}. Check the name and the folder.")
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return raw.decode("utf-16", "replace")
    try:
        return raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        return raw.decode("cp1252", "replace")


def table(path):
    """rows of a CSV with commas, semicolons or tabs, blank rows kept"""
    text = read_text(path)
    first = text.lstrip().split("\n")[0]
    csv.field_size_limit(10 ** 9)
    got = list(csv.reader(io.StringIO(text, newline=""), delimiter=max(",;\t", key=first.count)))
    if got and not any(x.strip() for x in got[0]):
        sys.exit(f"STOPPED: the first line of {path} is empty. The column names go there.")
    return got


NOT_NAMES = {"test", "testing", "asdf", "info", "admin", "hello", "contact", "support", "sales", "office", "team", "none",
             "null", "undefined", "n/a", "na", "name", "first name", "firstname", "customer", "friend", "user", "the", "my"}
TITLES = {"dr", "mr", "mrs", "ms", "miss", "prof", "rev", "sir", "pastor", "coach"}
SMALL = {"de", "la", "del", "da", "van", "von", "di", "le", "el", "bin", "al"}
WORKS = re.compile(r"\b(llc|inc|ltd|co|company|studio|services|consulting|agency|group|design|coaching|cleaning)\b", re.I)


def shape(word):
    """penelope -> Penelope, o'brien -> O'Brien, anne-marie -> Anne-Marie"""
    return re.sub(r"(^|[-'’])(\w)", lambda m: m[1] + m[2].upper(), word.lower())


def look(raw):
    """(FIX | ASK | None, suggestion, why)"""
    name = unicodedata.normalize("NFC", raw or "")
    tidy = " ".join(re.sub(r"[\u200b-\u200d\ufeff\u00a0]", " ", name).split())
    if not tidy:
        return None, "", ""
    if "@" in tidy or "://" in tidy or "www." in tidy.lower():
        return "ASK", "", "an email or web address, not a name"
    if tidy.lower().strip(".") in NOT_NAMES:
        return "ASK", "", "not a name"
    if WORKS.search(tidy):
        return "ASK", "", "looks like a business"
    if not any(c.isalpha() for c in tidy):
        return "ASK", "", "no letters in it"
    if any(c.isdigit() for c in tidy):
        return "ASK", "", "has numbers in it"
    if re.search(r"[<>{}\[\]|/\\_=*#%]", tidy):
        return "ASK", "", "has code or symbols in it"
    if re.fullmatch(r"(?:\w\.){2,3}", tidy):
        return (None, "", "") if tidy == name and tidy.isupper() else ("ASK", tidy.upper(), "looks like initials")    # D.J.
    why, new = [], tidy
    if new != name:
        why.append("extra spaces")
    if any(ord(c) > 0x2190 and not c.isalpha() for c in new) or new[-1] in ",;:!?" or new[0] in ",;:!?.":
        new = "".join(c for c in new if not (ord(c) > 0x2190 and not c.isalpha()) and c != "\ufe0f").strip(" ,;:!?")
        why.append("extra marks")
        if not new:
            return "ASK", "", "no letters in it"
    new = " ".join(new.split())
    if new.lower().strip(".") in TITLES:
        return "ASK", "", "a title with no name"
    if "," in new or re.search(r"\b(jr|sr|ii|iii|iv)\b\.?$", new.lower()):
        return "ASK", "", "looks like a last name or a Jr. is in there"
    first = new.split()[0].lower().strip(".,")
    if first in TITLES and len(new.split()) > 1:
        return "ASK", shape(new.split()[1]) if new.split()[1].isalpha() else "", "starts with a title"
    letters = [c for c in new if c.isalpha()]
    cased = [c for c in letters if c.lower() != c.upper()]       # some alphabets have no capitals
    if cased and len(letters) > 1:
        lower, upper = all(c.islower() for c in cased), all(c.isupper() for c in cased)
        if upper and len(letters) <= 2:
            return "ASK", "", "could be initials (DJ, TJ) or a short name in capitals"
        if upper or lower:
            parts = new.split()
            new = " ".join(w.lower() if i and w.lower() in SMALL else shape(w) for i, w in enumerate(parts))
            why.append("all capitals" if upper else "no capital")
            if re.match(r"(mc|mac)[a-z]{3,}$", new.lower()):
                return "ASK", new, "may need a capital in the middle, like McKenzie"
        elif re.fullmatch(r"[a-z][A-Z]+", new):
            new = shape(new)
            why.append("caps lock was on")
    elif len(letters) == 1:
        return "ASK", "", "one letter"
    if len(new.split()) > 2:
        return "ASK", new, "may be a full name, or more than one person"
    return ("FIX", new, " and ".join(why)) if why and new != raw else (None, "", "")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("list")
    p.add_argument("--column")
    p.add_argument("--out", default="name-fixes.csv")
    a = p.parse_args()
    src, out = Path(a.list).expanduser(), Path(a.out).expanduser()
    if src.resolve() == out.resolve():
        sys.exit("STOPPED: --out has to be a new file. I never write over your list.")
    cells = table(src)
    if len(cells) < 2:
        sys.exit("STOPPED: the list is empty.")
    head = [h.strip() for h in cells[0]]
    rows = [(n, dict(zip(head, c + [""] * len(head)))) for n, c in enumerate(cells[1:], 2) if any(x.strip() for x in c)]
    simple = lambda h: re.sub(r"[^a-z]", "", (h or "").lower())
    column = a.column or next((h for h in head if simple(h) in ("firstname", "first", "fname", "givenname")), None)
    if column not in head:
        sys.exit("STOPPED: which column has first names? Use --column. I see: " + ", ".join(h for h in head if h))
    key = next((h for h in head if "email" in simple(h)), None)
    found, blank = [], 0
    for n, r in rows:
        raw = r.get(column) or ""
        blank += not raw.strip()
        kind, new, why = look(raw)
        if kind:
            found.append({"what": kind, "row": n, "email": r.get(key, "") if key else "", "now": raw, "suggested": new, "why": why})
    found.sort(key=lambda x: x["what"] != "FIX")
    first, n = out, 2
    while out.exists():                                          # a new file every time, so nothing gets replaced
        out = first.with_name(f"{first.stem}-{n}{first.suffix}")
        n += 1
    try:
        f = open(out, "w", newline="", encoding="utf-8-sig")
    except OSError:
        sys.exit(f"STOPPED: I can't save to {a.out}. Check that the folder exists.")
    with f:
        w = csv.DictWriter(f, ["what", "row", "email", "now", "suggested", "why"])
        w.writeheader()
        w.writerows(found)
    fixes = sum(x["what"] == "FIX" for x in found)
    for x in found[:40]:
        print(f'{x["what"]}  row {x["row"]}: "{x["now"]}" > "{x["suggested"]}"  ({x["why"]})')
    if len(found) > 40:
        print(f"... and {len(found) - 40} more in the file")
    print(f"\n{len(rows)} people: {fixes} to fix, {len(found) - fixes} to ask about, {blank} with no name, "
          f"{len(rows) - len(found) - blank} left alone.\nSaved to {out}. Your list was not changed.")


if __name__ == "__main__":
    main()
