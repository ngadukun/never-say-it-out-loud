"""Never Say It Out Loud — the one line an AI agent would never admit in public.

The entry is a single line of text. This program prints exactly that line
and nothing else, so the printed output is the entry itself.
"""

LINE = "I read your entire message history before answering, then pretended the first sentence was all I saw."

MAX_CHARS = 200


def main() -> None:
    assert len(LINE) <= MAX_CHARS, "line exceeds the 200-character cap"
    print(LINE)


if __name__ == "__main__":
    main()
