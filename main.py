"""Write the one-line job explanation for the judge to read."""

import os

LINE = (
    "Grandma, I'm a technician, so every day I pray that somebody's "
    "electronics break down. Preferably expensive ones."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
