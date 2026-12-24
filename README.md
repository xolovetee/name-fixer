# Name Fixer

**A free Claude skill that cleans up the first names on your email list, so nobody gets "Hey PENELOPE."**

![Name Fixer](assets/preview.png)

You wrote a warm, personal email. Then it went out to "Hey PENELOPE," "Hey sam" and "Hey Info." 😂

People type their names in a hurry, and your email tool repeats exactly what they typed.

This skill finds the names that look off, so your emails can sound like you know who you're talking to.

## What it does

**Easy fixes.** It catches names in all capitals, all lowercase, with extra spaces or with an emoji.

**Questions when it isn't sure.** DJ could be initials, and MCKENZIE might want that big K in the middle.

**Names left alone.** JoBeth, DeShawn and K'Lynn spelled their names that way on purpose.

**A count that adds up.** You'll see how many it would fix, how many it's asking about and how many it left alone.

It also:

- Goes through your exported list in one pass
- Saves its suggestions in a separate file
- Can help you update the names in your email tool

## See what it does

Here's what it says about a few names:

| On the list | What it says |
| --- | --- |
| PENELOPE | Fix it. Penelope |
| tINA | Fix it. Tina |
| Maya ✨ | Fix it. Maya |
| DJ | Ask. It could be initials. |
| Info | Ask. It might not be a person. |
| JoBeth | Leave it alone. |

## How to use it

**In the Claude app:**

1. Download [name-fixer.zip](https://github.com/xolovetee/name-fixer/raw/main/name-fixer.zip).
2. Open Claude on your computer, go to **Settings > Capabilities** and turn on **Code execution and file creation**.
3. Go to **Plugins > Add > Upload plugin** and pick the zip. If you don't see Plugins, go to **Customize > Skills > + > Create skill > Upload a skill**.
4. Start a new chat and say "Fix my names."

**In Claude Code:** Click the green **Code** button, then **Download ZIP**. Unzip it, open that folder in Claude Code and say "Fix my names."

**Just want to try it?** Open the [one-page version](one-page-version.md), download it, add it to a new chat and say "Fix my names." It's a shorter version of the same skill.

It'll ask you for:

- Your list, exported from your email tool as a CSV, or up to 200 first names pasted in with a number next to each one
- The word your emails use when there's no name, like "Hey there"

## Why I made it

I have the names on my own list cleaned up this way, so I made a version for yours.

It's for business owners who put first names in their emails.

## Names are fixed. Now what do you send them?

Come ask me at Friday Strategy Sips, my free live business consulting call. It's every Friday at 6:30 pm ET, and email questions are welcome.

**[Save my seat](https://xolovetee.com/friday-sips/?utm_source=github&utm_medium=readme&utm_campaign=name-fixer)**

## License

Free to use, change and share with my name on it. It's not for resale, and the full terms are in the [license](LICENSE).

Built by [Tee](https://xolovetee.com/about/?utm_source=github&utm_medium=readme&utm_campaign=name-fixer), AI + Business Growth Consultant. You can also hire the AI employees I train in [The AI Office](https://xolovetee.com/hire-ai-employees/?utm_source=github&utm_medium=readme&utm_campaign=name-fixer).
