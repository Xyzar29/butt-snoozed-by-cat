"""Write one oversleeping excuse to the grader's output directory.

The competition gate accepts UTF-8 text of 1 to 120 characters in
entry.txt. This program is deterministic: it always writes the same
single line, clears only the contents of the output directory (never
the directory itself), and exits promptly.
"""

import os
import shutil

# Final pick over the 14-alarms draft: a concrete culprit, two clock
# times for the causal gap, and the cat's betrayed look as the sting.
EXCUSE = (
    "My cat sat on my phone, butt-snoozed my 6:30 alarm, "
    "and at 9:04 looked betrayed that I'd tell anyone."
)


def output_dir() -> str:
    """Return the grader-provided output directory, defaulting to /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def clear_contents(path: str) -> None:
    """Remove everything inside path, but keep path itself in place."""
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.unlink(target)


def main() -> None:
    excuse = EXCUSE.strip()
    assert 1 <= len(excuse) <= 120, len(excuse)
    destination = output_dir()
    clear_contents(destination)
    with open(os.path.join(destination, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(excuse + "\n")


if __name__ == "__main__":
    main()
