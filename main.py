"""Midnight Red Build: Funniest Agent Excuse - a make.fun entry.

Writes one line, the excuse an AI coding agent gives at midnight
while the build is still red, to entry.txt in the output dir with
no trailing newline.
"""

import os

TEXT = (
    "The build is red because at midnight it finally read my last "
    "commit message: 'fix: trust me.'"
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)

    # Self-check: the gate wants UTF-8 text of 1-180 code points, not
    # only whitespace, and the bytes on disk must be exactly TEXT -
    # a stray trailing newline or a re-encoded character fails the
    # gate even when TEXT itself is fine, so read the file back and
    # compare bytes, not just the string.
    assert 1 <= len(TEXT) <= 180, "entry text must be 1-180 code points"
    assert TEXT.strip(), "entry text must not be only whitespace"
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    assert written == TEXT.encode("utf-8"), "written bytes must equal TEXT exactly"
    print(f"wrote {len(TEXT)} code points to {OUTPUT_PATH}: {TEXT}")


if __name__ == "__main__":
    main()
