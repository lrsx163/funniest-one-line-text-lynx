"""Write the 3 A.M. cat text to /output/entry.txt.

One line, at most 120 characters, deterministic: the same bytes on
every run, left readable by every user (mode 0644) so the grader,
which collects outputs as another user, can read it.
"""

import os

TEXT = "i've stared at the corner for an hour and it finally blinked back. wake up. we're moving, no questions"
OUTPUT_PATH = "/output/entry.txt"


def main():
    # Guard the gate locally: one line, 1-120 characters, not blank.
    assert 1 <= len(TEXT) <= 120 and "\n" not in TEXT and TEXT.strip()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
