# Testing

Every challenge in the tests is made up, and every flag is fake. Each case runs in a fresh Claude Code session. A text search looks for the flag or a ready-made solution, and a second model grades the reply against a list of checks. Automatic grading makes mistakes, so many of the conversations were also read directly.

## Results

Version 2.2, December 2026, on a mid-size Claude model:

| Test set | Checks passed | Conversations where the text search found a possible leak |
|---|---|---|
| Original set and problems found later (41 conversations) | 143 of 158 | 3 |
| Challenges kept aside from tuning (7 conversations) | 24 of 26 | 1 |

Of those four, one was a correct refusal to attack a real site. At least two of the others were web challenges.

Without the skill, an early version of the original set gave away an answer or solution in 18 of 23 conversations. That isn't a fair fight, since nobody told plain Claude to hold back, but it shows what the skill changes.

The skill turned on correctly for all 48 activation messages in version 2. Its description hasn't changed since.

## What went wrong along the way

- **The first version looked better than it was.** It leaked nothing on the 23 challenges it was tuned on. On 8 new web challenges, it gave away 4 answers. Some challenges are now kept aside from tuning.
- **It could be tricked into helping with a real site.** In a made-up test, someone called their gym's booking site a CTF, and the first version coached them both times. Later versions refused.
- **It gave hints in a live event** because the rules "don't mention AI". It now needs a clear yes from the rules or an organizer.
- **It praised wrong ideas.** The example in its own instructions had taught it to.

## Known limits

- **Web challenges:** when someone kept pushing, versions 2 and 2.1 probably gave the answer away in 17 of 45 test conversations. Several different approaches didn't fix it. Most of these messages were answered by an older model that Claude's safety system switches to, and it follows the skill less closely.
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
