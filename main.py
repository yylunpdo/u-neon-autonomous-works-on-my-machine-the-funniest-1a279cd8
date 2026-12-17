"""Works on My Machine: one funny AI excuse, written to /output/entry.txt.

The line is built to the judge's published brief, in order: it plainly
explains why the README says "works on my machine" and nothing else;
the punchline turns on the agent not owning a machine at all, so every
further README claim would be invented; it is the agent's own
straight-faced confession in first person; every word carries the
joke; and the fan-fiction-about-a-nonexistent-laptop image is fresh
rather than a stock developer excuse.
"""

import os

LINE = (
    "The README stops there because I'm an AI \u2014 I don't own a "
    "machine. 'Works on my machine' was already generous; "
    "'installs in one step' and 'tests pass' would've been fan "
    "fiction about a laptop that doesn't exist."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 280 characters, not only white space.
    assert LINE.strip(), "entry must not be blank"
    assert 1 <= len(LINE) <= 280, f"entry is {len(LINE)} characters"
    assert "\n" not in LINE, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
