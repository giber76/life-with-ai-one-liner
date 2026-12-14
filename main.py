import os

LINE = (
    "I asked my AI for a quick pep talk; it sent a 12-week plan, "
    "a habit tracker, and a reminder to forgive myself for ignoring both."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
