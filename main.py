"""Write one text message from an empty desk mug at 3 PM."""

import os

TEXT = (
    "hi, it's your mug. 3pm, empty since noon, staring at my own bottom. "
    "i've taken your afternoon hostage. refill me and nobody's "
    "productivity gets hurt."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
