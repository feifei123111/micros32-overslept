import os

# Polish pass: the update percentage makes the excuse feel documented.
LINE = (
    "I overslept because my dream was stuck at 99% on a loading "
    "screen, and nobody wakes up mid-update."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
