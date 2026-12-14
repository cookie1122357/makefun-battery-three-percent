import os

LINE = (
    "Three percent left, and you spent my whole life filming lunch "
    "while ignoring every charger you own."
)


def main():
    # Gate: one line, at most 25 words and 200 characters.
    assert len(LINE.split()) <= 25 and len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
