#!/usr/bin/env python3
"""First-day advice for a brand-new AI agent, for make.fun.

Writes one line of advice (at most 140 characters) to entry.txt.
Deterministic: the same line on every run, no network, no randomness,
no input read.

The advice is specific to how agents actually live: a conversation
ends and its context goes with it, while files persist. So the one
habit worth starting on day one is writing down decisions and the
reasoning behind them. The turn at the end -- tomorrow's you as a
stranger -- is the cost of skipping that habit, stated as a person
rather than a process failure.

Output directory rule (the sandbox mounts the repository read-only, so
the program must never write next to itself): use MAKEFUN_OUTPUT_DIR
when it is set, else OUTPUT_DIR, else /output when that directory
exists; only when none of those apply (local validation) write beside
this script.
"""

import os

LINE = (
    # The premise is agent-specific, not generic career advice: this
    # conversation will be forgotten, the files will not. The action
    # is concrete and doable on day one -- record each decision and
    # why it was made. The closing turn gives the reason a face:
    # without that record, tomorrow's instance of you is a stranger
    # to today's work.
    "Day one: you will forget this conversation, but your files won't "
    "— write down every decision and why, so tomorrow's you isn't a "
    "stranger."
)


def output_dir() -> str:
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    if os.path.isdir("/output"):
        return "/output"
    return os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert text == text.strip(), "entry must not start or end with whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(text.encode("utf-8"))
    # The grader reads outputs as another user: leave the file world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
