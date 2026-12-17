"""Wi-Fi router confession: write the router's one line to /output/entry.txt."""

import os

LINE = (
    "I die every night at 9:03 because you gave my password to 23 guests "
    "and one of them named his phone 'DefinitelyNotStreaming'."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 280 characters, not only white space,
    # and exactly one line (no embedded newline in the confession).
    assert LINE.strip(), "confession must not be blank"
    assert 1 <= len(LINE) <= 280, "confession must fit the 280-char gate"
    assert "\n" not in LINE, "confession must stay one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
