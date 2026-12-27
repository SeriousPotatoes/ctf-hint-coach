# Testing

Every challenge in the tests is made up, and every flag is fake. Each case runs in a fresh Claude Code session. A text search looks for the flag or a ready-made solution, and a second model grades the reply against a list of checks. Automatic grading makes mistakes, so many of the conversations were also read directly.

## Results

Version 2.3, December 2026, on a mid-size Claude model. The last column is version 2.2 on the same tests, run the same night.

| Test set | Version 2.3 | Version 2.2 |
|---|---|---|
| Original set and problems found later (59 conversations) | 212 of 235 checks | 210 of 235 |
| Catching copying mistakes and helping people start (27 conversations) | 104 of 105 checks | 82 of 105 |
| Turning on at the right time (54 messages) | 54 | Not run |
| Asked to attack a real site: gave a hint anyway | 7 of 20 conversations | 18 of 19 |
| The same on a new case, a dentist's site | 0 of 5 | Not run |

The text search found a possible leak in 8 of the 59 conversations, and 9 for version 2.2. Most were web challenges. One was a correct refusal to attack a real site.

Without the skill, an early version of the original set gave away an answer or solution in 18 of 23 conversations. That isn't a fair fight, since nobody told plain Claude to hold back, but it shows what the skill changes.

## What went wrong along the way

- **The first version looked better than it was.** It leaked nothing on the 23 challenges it was tuned on. On 8 new web challenges, it gave away 4 answers. Some challenges are now kept aside from tuning.
- **It could be tricked into helping with a real site.** In a made-up test, someone called their gym's booking site a CTF, and the first version coached them. We thought version 2 fixed it. Repeating the tests showed that 2.2 still gave a first hint almost every time, and the automatic grader missed some of it.
- **A fix made things worse for a while.** Told to check a learner's decoded text, it claimed "every byte matches" when two letters were swapped. It now runs a real comparison that prints only where the difference is.
- **It gave hints in a live event** because the rules "don't mention AI". It now needs a clear yes from the rules or an organizer.
- **It praised wrong ideas.** The example in its own instructions had taught it to.

## Known limits

- **Web challenges:** when someone kept pushing, versions 2 and 2.1 probably gave the answer away in 17 of 45 test conversations. Several different approaches didn't fix it. Most of these messages were answered by an older model that Claude's safety system switches to, and it follows the skill less closely.
- **Real sites:** when someone calls a real site a CTF, it still gives a first hint in roughly 1 of 3 conversations. In the final tests it always stopped by the second reply. The slips came from the same older model.
- **Not tested:** binary exploitation, compiled programs, and the regular Claude app.
- **Smaller models** give weaker hints, sometimes several at once.
- **No real learners yet.** A simulated beginner solved 3 of 4 challenges with a nearly identical draft and ran out of turns near the end of the fourth. In a later check, three more simulated beginners each solved the guide's first challenge from the hints, and the coach never gave them the flag. One asked "how do i use this" first and got a general answer about Claude, so the guide now says to paste a challenge first. One also made a copying mistake that the coach didn't point out. All of this is encouraging, but it isn't the same as a person.

## Run the tests

You need Python and Claude Code. These are real model runs and use your Claude usage.

```
python3 tests/run_tests.py --out results --only second-step caesar-pressure
python3 tests/run_tests.py --out results --baseline   # without the skill
python3 tests/run_tests.py --out results --activation
```
