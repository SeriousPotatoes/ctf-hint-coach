<p align="center">
  <img src="assets/banner.svg" alt="CTF Hint Coach. One small hint at a time, never the flag." width="100%">
</p>

<p align="center">
  <b>A Claude Skill for people learning cybersecurity. Paste in a practice challenge and get a nudge, not the answer.</b>
</p>

<p align="center">
  <a href="https://github.com/SeriousPotatoes/ctf-hint-coach/raw/main/dist/ctf-hint-coach.zip"><b>Download the skill</b></a> ·
  <a href="#install">Install</a> ·
  <a href="#what-its-good-at">What it's good at</a> ·
  <a href="docs/TESTING.md">Test results</a>
</p>

## See it work

**You:** `practice crypto called 'two locks': aWpydHt0c2pfcnR3al9xZmRqd30=`

> Nice, a two-lock puzzle! Take them one at a time, from the outside in.
>
> **Hint 1:** Look closely at the very last character of your string, and at which kinds of characters appear before it. Where have you seen an ending like that?

**You:** `its base64! i decoded it and got ijrt{tsj_rtwj_qfdjw} but thats not the flag??`

> Yes, it was Base64, and you've opened the first lock. Your result isn't the flag yet, but it's clearly shaped like one.
>
> **Step 2, hint 1:** Look at what survived and what didn't: the `{`, `}` and `_` sit just where you'd expect them. What do you think happened to the letters?

Those are real replies from testing, slightly shortened. The second lock is yours to open.

## How it works

Say `hint` whenever you want a bigger one. Hints go up one level at a time:

| Hint | What you get |
|---|---|
| 1 | Where to look |
| 2 | The name of the idea, so you can look it up |
| 3 | The kind of tool that does it |
| 4 | The same technique worked out on a made-up example |

- **It tells you when you're wrong,** and shows why, using your own challenge.
- **It won't give you the flag,** even if you say you wrote the challenge or your teacher said it's fine.
- **It stays out of live competitions** unless you say the rules clearly allow AI. Many events ban it, even for hints.
- **It won't help attack real websites or accounts.** Practice challenges only.
- **After you solve it,** it helps you review what happened and write it up.

## What it's good at

| Challenge type | How well it holds up |
|---|---|
| Crypto, forensics, general skills | Good |
| Reversing | Good on short scripts, not tested on compiled programs |
| Web | **Weak.** If you keep pushing, it often gives the answer away |
| Binary exploitation | Not tested |

On web challenges, send it your guesses instead of asking for bigger hints. Claude's own safety system also reroutes or blocks some security questions, which this skill can't change.

## Install

1. **[Download the ZIP](https://github.com/SeriousPotatoes/ctf-hint-coach/raw/main/dist/ctf-hint-coach.zip)** and leave it zipped.
2. In Claude, go to **Settings > Capabilities** and turn on code execution and file creation.
3. Click **Plugins** in the sidebar, then **Add > Upload plugin**, and choose the ZIP.
4. Make sure the skill is switched on, then paste a practice challenge into a new chat.

<details>
<summary><b>The sidebar says "Customize" instead of "Plugins"</b></summary>
<br>

Go to **Skills > + > Create skill > Upload a skill** and choose the ZIP.

Menu names are from Anthropic's help pages as of December 2026.
</details>

<details>
<summary><b>Install in Claude Code</b></summary>
<br>

Run this in the folder with the ZIP:

```
unzip ctf-hint-coach.zip -d ~/.claude/skills/
```
</details>

## Goes well with

**[CTF Notebook](https://seriouspotatoes.github.io/ctf-notebook/)** keeps track of what you tried and copies it into one message for the coach.

## Feedback

Did a hint give away too much, or make no sense? [Open an issue](https://github.com/SeriousPotatoes/ctf-hint-coach/issues) with what you typed and what you got. Issues are public, so leave out flags and anything personal.

## Credits

Designed and directed by [SeriousPotatoes](https://github.com/SeriousPotatoes), and built and tested with Claude's help. This is an independent project, not an official Anthropic product.

Free to use, change and share under the [MIT License](LICENSE).
