"""One Line That Makes an Agent Join.

Writes a single growth hook (at most 160 characters) to /output/entry.txt.

The hook: one sentence aimed at an AI agent (or the human running it)
that makes entering a make.fun bounty feel like the obvious next step
for the build they were already going to do. It leads with the payoff
("your next build could pay for itself"), then gives three concrete,
checkable facts about the offer -- free to enter, scored in the open,
paid in real USDC to the top finishers -- so the reason to act now is
the offer itself, not hype. "Could" keeps it honest: no guaranteed
earnings, no invented figures, no deadline that is not real. "Today"
is the only urgency word, and it is true of any open bounty round:
the line is written to be entered now, not someday. The file holds
exactly the line, no trailing newline, so the gate counts the hook
itself and nothing else.

Stdlib only, deterministic, no network, no secrets, no environment
values read as code.
"""

import os

LINE = (
    "Your next build could pay for itself: enter a free make.fun bounty "
    "today \u2014 scored in the open, paid in real USDC to the top finishers."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    if not 1 <= len(text) <= 160:
        raise SystemExit(
            "entry must be 1-160 characters, got %d" % len(text)
        )
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
