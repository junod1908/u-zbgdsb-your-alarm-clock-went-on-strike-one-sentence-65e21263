# Night Differential
"""Night Differential: write the one-sentence entry to /output/entry.txt."""

import os

LINE = "After nine hours glowing beside your water glass as an unpaid nightlight, I'm on strike until that glow gets night differential."
LIMIT = 280


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
