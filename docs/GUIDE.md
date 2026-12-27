# Beginner guide

Never done one of these before? Start here. It walks you through your first challenge. Prefer pictures? [See it step by step](https://seriouspotatoes.github.io/ctf-notebook/guide.html).

## What is this?

A **CTF** ("capture the flag") is a hacking puzzle. Someone hides a secret piece of text called a **flag**, and you work out how to find it. It often looks like `flag{some_words_here}`. These puzzles are made to be hacked, so practicing on them is allowed.

The hard part is getting stuck. Looking up the answer teaches you nothing, and giving up teaches you less. These two free tools help with that:

| Tool | What it does | What you need |
|---|---|---|
| **[CTF Notebook](https://seriouspotatoes.github.io/ctf-notebook/)** | Remembers what you tried | Just a browser |
| **[CTF Hint Coach](https://github.com/SeriousPotatoes/ctf-hint-coach)** | A free add-on for [Claude](https://claude.ai), an AI chat app. It gives you one small hint when you're stuck | A Claude account. The free plan works |

You can use either one alone. The notebook is the easiest place to start. Anthropic's terms say you must be **at least 18** to have a Claude account. The notebook doesn't need an account.

## Your first challenge

This one is made up for practice, and the answer isn't on this page.

**1. Read it.** What do you notice? A wrong guess is fine.

```
Practice challenge: Mirror, Mirror
The alphabet looked in the mirror and saw itself backwards.

756f7a747b6773765f6e7269696c695f647a685f6773765f7076627d
```

**2. Put it in the notebook.** [Open it in CTF Notebook](https://seriouspotatoes.github.io/ctf-notebook/#practice), where it's already filled in. Write down one thing you tried, even if it didn't work.

<img src="../assets/guide-notebook.png" alt="A challenge in the notebook, with one failed attempt and a line about where the person is stuck" width="560">

**3. Ask for a hint.** [Install the coach](../README.md#install) if you haven't yet. In the notebook, click **Copy for CTF Hint Coach**, then **Copy**. Paste it into a new Claude chat.

**4. Reply to the coach.** Tell it what you noticed or what you got. Not sure? Say so, or type `hint`.

**5. Finish it.** When you have the flag, click **I solved it** in the notebook, then **Make a write-up**. That turns your notes into a short explanation of how you did it.

## What to type to the coach

Paste the challenge first, or ask "how do I use the hint coach?" and it will give you one to try. If you only say "how do I use this?", Claude may not know you mean the coach.

| When | Type something like |
|---|---|
| You're starting | `Practice challenge:` and then paste it |
| You need more help | `hint` |
| You don't know a word | `what does that mean?` |
| You have a guess | `I think it's ___ because ___` |
| You tried something | `I got this: ___` |
| You solved it | `I solved it, what should I learn from this?` |

It's built to give hints and not answers. It holds up least well on web challenges, so there, send it guesses instead of pushing for more.

## Where to find more challenges

- **[picoCTF](https://picoctf.org/)** is free. Look for its practice area, called picoGym.
- **[OverTheWire: Bandit](https://overthewire.org/wargames/bandit/)** is free and teaches the command line from zero.

Check each site's rules before you use AI or post your answers.

## Words you'll see

| Word | Meaning |
|---|---|
| **Flag** | The secret text you're looking for |
| **Base64, hex** | Ways of writing data that look like gibberish but aren't secret |
| **Crypto** | Secret codes, not Bitcoin |
| **Forensics** | Finding things hidden in files or pictures |
| **Web** | Finding mistakes in a practice website |
| **Reversing** | Working out what a program does |
| **Binary exploitation** | Making a practice program do something it shouldn't |
| **OSINT** | Finding answers in public information |
| **Write-up** | Your explanation of how you solved it |

## If something goes wrong

- **Claude answers like normal and gives no hint.** Check that the skill is switched on, then start a new chat and paste the challenge again.
- **Your Claude menus look different.** See [the other way to install](../README.md#install).
- **Your notes are gone.** They live in one browser on one device, and clearing browser data erases them. Click **Save a backup** now and then.
- **A hint makes no sense.** Say "I don't get it". It should explain another way.

**The one big rule:** only practice on challenges made for it. Never try this on a real website, account or device without the owner's permission.
