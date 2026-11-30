"""Write the Monday Morning Commit Message entry to /output/entry.txt.

One sentence, in the voice of a git commit message, explaining why
production broke on Monday morning. Deterministic: the same bytes on
every run, Python standard library only, no network.
"""

import os

LINE = (
    "fix: the health check pinged the office Wi-Fi router instead of "
    "the server, so prod was down all weekend and the dashboard stayed green"
)

OUTPUT_PATH = "/output/entry.txt"

# Gate: entry.txt must be 1 to 200 characters of UTF-8 text, and the
# line must contain no em dash (antislop R-02) and no trailing newline.
assert 1 <= len(LINE) <= 200, "entry line out of gate range"
assert "\u2014" not in LINE, "em dash forbidden in entry line"
assert LINE == LINE.strip(), "entry line must not start or end with whitespace"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    # Read back and confirm the file holds exactly the line, nothing else.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == LINE, "written entry does not match the line"


if __name__ == "__main__":
    main()
