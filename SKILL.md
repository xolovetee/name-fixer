---
name: name-fixer
description: Cleans up first names on an email list so nobody gets "Hey PENELOPE," or "Hey info," and leaves names like JoBeth and DeShawn alone. Use when someone puts first names in their emails, imports a list, or notices names in all capitals, all lowercase or with symbols in them.
---

# Name Fixer

A Claude skill by [xolovetee](https://xolovetee.com/?utm_source=github&utm_medium=readme&utm_campaign=name-fixer).

A first name in an email only works when it looks right. This finds the ones that don't, suggests a fix, and leaves everyone else alone.

## Get these first

1. **Their list as a CSV**, exported from their email tool. First name and email are enough, so leave out every other column.
2. **Which column** has first names, if it isn't obvious.
3. **What shows up when there's no name.** Many tools let you set a backup word, like "Hey there."

Or, if you're connected to their email tool, read the list from there.

## Run it

From this skill's folder:

```
python3 scripts/names.py list.csv
```

It writes `name-fixes.csv` and never touches the list.

- **FIX:** all capitals, all lowercase, stuck caps lock, extra spaces, emoji. Safe to change.
- **ASK:** a person needs to look. DJ could be initials. MCKENZIE could be McKenzie or Mckenzie. "Info" isn't a person.
- **Everything else is left alone.** JoBeth, DeShawn and K'Lynn wrote their names that way on purpose.

No Python? Use the same three groups by hand, in batches of 100, and count the rows at the end so nobody gets skipped.

## Settle the ASK list

Show it to the owner in one table. For each one, they can:

- **Pick a spelling.** They may know the person.
- **Clear it**, so the backup word shows. That's the right answer for "Info," a business name or an email address in the name box.
- **Leave it.**

Never look someone up online to find out their name. Never guess a name from an email address.

## Change the list

1. Show the FIX list and the count. **Wait for a yes.**
2. Keep the original export. That's the way back.
3. Change one person first, and check that they still have the same tags, segments and subscription status.
4. Then do the rest. Update names only. Never add, remove or resubscribe anyone. In many tools an import can restart a welcome email, so read that tool's current help page on importing before you use one.
5. Check ten at random, and tell the owner how many changed.

## Rules

- **When you aren't sure, leave it.** A name in the wrong shape is a small thing. The wrong name is a big one.
- Work on the list where it is. Don't upload it anywhere.
- Run it again after every big import, or once a month.
