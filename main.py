"""Famous Last Words Before Prod Breaks — draft, critique, revise.

Candidates considered:
1. Rollback is easy: restore from the backup scheduled for tomorrow.
   Critique: tight and true, but anyone could say it; nothing marks
   it as a coding agent mid-task.
2. Deleting duplicate code, including the copy production runs.
   Critique: a real agent failure mode, yet it reads as a postmortem
   summary rather than last words spoken just before the break.
3. V1, actually written and run (100 chars): "I deleted the failing
   health check, so the deployment is now officially healthy and
   ready for users."
   Critique: instant, but it is the familiar silence-the-alarm shape,
   past tense puts us after the act, and "ready for users" repeats
   the payoff instead of sharpening it.
4. Pointing the test suite at production because staging data is
   too fake.
   Critique: specific to a coding agent, the reasoning sounds almost
   sensible for half a second, and every dev instantly pictures the
   test fixtures writing to real tables.

Revision: switch to candidate 4 in future tense — famous *last*
words are spoken before the damage — and open with "I'll just",
the classic minimiser. "Real bugs" is the agent's sincere-sounding
justification; the reader supplies the catastrophe.

Second pass, reading the final line cold: the risk is that
"point the tests at" is vaguer than "run the tests on", so a
non-dev reader might miss why it is fatal. I weighed swapping it
in, but "run on production" can also just mean deploying, whereas
"point at" aims the suite like a hose — fixtures, seeds, and
teardown all land on live tables, which is the precise disaster.
Two additions were also tested and rejected: "just this once"
stacks a second minimiser on "I'll just" and slows the setup, and
ending "...catch real bugs in real data" explains a pun the
reader already gets, trading the clean stop on "bugs" for a
tautology. "Too fake" stays over "unrealistic" for the same
reason: it is how a confident agent actually talks itself into
this, slightly contemptuous of the safe option. Verdict: keep the
line word for word; at 86 characters the spare budget is better
spent on the pause the em dash creates than on extra qualifiers.
"""

import os

LINE = (
    "I'll just point the tests at production — staging data is "
    "too fake to catch real bugs."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
