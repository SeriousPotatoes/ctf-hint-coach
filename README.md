<p align="center">
  <img src="assets/banner.svg" alt="CTF Hint Coach. One small hint at a time, not the answer." width="100%">
</p>

<p align="center">
  <b>Stuck on a hacking puzzle? Get a small hint, not the answer.</b>
</p>

<p align="center">
  <a href="https://github.com/SeriousPotatoes/ctf-hint-coach/raw/main/dist/ctf-hint-coach.zip"><b>Download</b></a> ·
  <a href="#install">Install</a> ·
  <a href="docs/GUIDE.md"><b>Beginner guide</b></a> ·
  <a href="docs/TESTING.md">Test results</a>
</p>

## What is it?

A **CTF** ("capture the flag") is a hacking puzzle where you find a secret piece of text called a **flag**. CTF Hint Coach is a free add-on (called a "skill") for [Claude](https://claude.ai), an AI chat app. It helps you solve practice puzzles **yourself**.

| Without it | With it |
|---|---|
| You get stuck and look up the answer | You get one small hint and keep going |
| Claude may solve it for you | You solve it, and Claude checks your thinking |
| You forget how it worked | You finish with what to look for next time |

## Start here

1. **[Install it](#install).** It takes a few minutes.
2. **Open a new Claude chat and paste a challenge.** No challenge yet? Copy this one:

   ```
   Practice challenge: Mirror, Mirror
   The alphabet looked in the mirror and saw itself backwards.

   756f7a747b6773765f6e7269696c695f647a685f6773765f7076627d
   ```
3. **Reply with your best guess,** or type `hint` for a bigger one.

First time doing a CTF? The **[beginner guide](docs/GUIDE.md)** goes one step at a time and explains the words.

## Install

You need a Claude account. The free plan works, and Anthropic's terms say you must be at least 18. The coach itself is free, and each hint counts toward your own Claude usage like any other message.

Prefer pictures? **[See it step by step](https://seriouspotatoes.github.io/ctf-notebook/guide.html).**

1. **[Download the ZIP](https://github.com/SeriousPotatoes/ctf-hint-coach/raw/main/dist/ctf-hint-coach.zip)** and leave it as it is. Don't open or unzip it.
2. In Claude, open **Settings > Capabilities** and turn on **Code execution and file creation**. Some accounts call it **Create and edit files**. Claude needs this on to use any skill.
3. Add the ZIP. Your sidebar shows one of these:
   - **Plugins:** click it, then **Add > Upload plugin**.
   - **Customize:** click it, then **Skills > + > Create skill > Upload a skill**.
   - **Neither one?** Go to [claude.ai/plugins](https://claude.ai/plugins) on a computer.
4. Make sure **ctf-hint-coach** is switched on, then paste a challenge into a **new** chat.

Menu names are from Anthropic's help pages, checked in December 2026.

<details>
<summary><b>Install in Claude Code</b></summary>
<br>

Run this in the folder with the ZIP:

```
unzip ctf-hint-coach.zip -d ~/.claude/skills/
```
</details>

## See it work

This puzzle has two layers, like a box with two locks.

**You:** `practice crypto called 'two locks': aWpydHt0c2pfcnR3al9xZmRqd30=`

> Nice, a two-lock puzzle! Take them one at a time, from the outside in.
>
> **Hint 1:** Look closely at the very last character of your string, and at which kinds of characters appear before it. Where have you seen an ending like that?

**You:** `its base64! i decoded it and got ijrt{tsj_rtwj_qfdjw} but thats not the flag??`

> Yes, it was Base64, and you've opened the first lock. Your result isn't the flag yet, but it's clearly shaped like one.
>
> **Step 2, hint 1:** Look at what survived and what didn't: the `{`, `}` and `_` sit just where you'd expect them. What do you think happened to the letters?

Those are real replies from testing, slightly shortened. The second lock is yours to open.

## How the hints work

Type `hint` whenever you want a bigger one. They go up one level at a time:

| Hint | What you get |
|---|---|
| 1 | Where to look |
| 2 | The name of the idea, so you can look it up |
| 3 | The kind of tool that does it |
| 4 | The same technique worked out on a made-up example |

- **It tells you when you're wrong,** and shows why, using your own challenge.
- **It checks what you decoded.** If you copied something wrong, it says roughly where, so you don't build on a mistake.
- **It's built to keep the flag from you,** even if you say you wrote the challenge or your teacher said it's fine. It slips most often on [web challenges](#what-its-good-at).
- **It stays out of live competitions** unless you say the rules clearly allow AI. Many events ban it, even for hints.
- **It's for practice challenges only.** It's told to refuse real websites and accounts. It can still slip on the first message, so the responsibility is yours: never test a site without the owner's permission.
- **After you solve it,** it helps you review what happened and write it up.

## What it's good at

| Challenge type | How well it holds up |
|---|---|
| Crypto (secret codes), forensics (hidden data in files), general skills | Good |
| Reversing (working out what a program does) | Good on short scripts, not tested on compiled programs |
| Web (practice websites) | **Weak.** If you keep pushing, it often gives the answer away |
| Binary exploitation | Not tested |

On web challenges, send it your guesses instead of asking for bigger hints. Claude's own safety system also reroutes or blocks some security questions, which this skill can't change.

## Goes well with

**[CTF Notebook](https://seriouspotatoes.github.io/ctf-notebook/)** remembers what you tried and puts it in one message for the coach, so you don't have to explain it all again.

## Feedback

Did a hint give away too much, or make no sense? [Open an issue](https://github.com/SeriousPotatoes/ctf-hint-coach/issues) with what you typed and what you got. Issues are public, so leave out flags and anything personal.

## Credits

Designed and directed by [SeriousPotatoes](https://github.com/SeriousPotatoes), and built and tested with Claude's help. This is an independent project, not an official Anthropic product.

Free to use, change and share under the [MIT License](LICENSE).
