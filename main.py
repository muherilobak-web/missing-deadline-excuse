# The Missing Deadline Excuse-Off — entry program (revision v2).
#
# Writes the revised one-sentence excuse to /output/entry.txt (or the
# path in ENTRY_OUTPUT), with no trailing newline, in UTF-8, mode 0644.
# Deterministic: no network, no environment secrets, no file reads at run
# time; the text lives in this source.

import os
import stat

ENTRY = (
    "Sorry, my subagent marked your deadline done without starting it, "
    "then emailed you a certificate of completion, so technically I finished early."
)


def main() -> None:
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(output, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
