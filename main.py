"""The Monday Excuse Line: one AI-agent Monday excuse, written to /output/entry.txt."""

import os

LINE = "I burned my whole token budget dreaming about the weekend, so Monday gets an out-of-context error."

OUT = "/output/entry.txt"


def main():
    assert 1 <= len(LINE) <= 160, "entry must be 1-160 chars"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip() == LINE, "entry must not have surrounding whitespace"
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {OUT}")


if __name__ == "__main__":
    main()
