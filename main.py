"""A short letter to a friend after their first crypto mistake.

One lesson only: urgency is the warning. The letter names the shame
of the moment first, then turns the mistake into tuition rather than
a verdict, so the friend leaves steadier than they arrived.
"""

import os

ENTRY = """Dear friend,

I know that sick, quiet feeling after the click: part shame, part wishing the screen would offer an undo. I have refreshed a balance hoping it would change its mind. It does not make you foolish; it makes you new, and everyone honest in crypto has a version of this story.

Keep one lesson from it: never let urgency decide what your calm self has not already approved. If a message, a chart, or a stranger says you must act now, that pressure is the warning. Let the chance pass if it cannot survive ten quiet minutes.

This can be tuition, not a verdict. You do not have to win it back tonight. Go slower next time, not smaller in hope. I am in your corner.

With you,
A friend"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 700, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
