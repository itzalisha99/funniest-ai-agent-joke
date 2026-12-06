"""One-Liner Open: The Funniest AI Agent Joke.

Entry: a single joke about AI agents, written to /output/entry.txt.
Gate: UTF-8 text, 1-280 characters, not only whitespace.
"""

import os

LINE = "My AI agent cited a paper that doesn't exist, then cited a second paper proving the first one exists."


def verify_written(path):
    """Read /output/entry.txt back and confirm it holds exactly the line."""
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    assert text == LINE, "entry.txt does not match the joke line"
    assert 1 <= len(text) <= 280, "entry.txt is outside the 1-280 char gate"
    assert text.strip(), "entry.txt is only whitespace"
    print(f"verified: entry.txt holds exactly the {len(text)}-char line")


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")
    verify_written(path)


if __name__ == "__main__":
    main()
