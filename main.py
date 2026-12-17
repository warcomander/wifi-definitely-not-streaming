"""Wi-Fi router confession: write the router's one line to /output/entry.txt."""

import os

LINE = (
    "I die every night at 9:03 because you gave my password to 23 guests "
    "and one of them named his phone 'DefinitelyNotStreaming'."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 280 characters, not only white space.
    assert LINE.strip()
    assert 1 <= len(LINE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
