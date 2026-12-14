import os

LINE = (
    "I overslept because my dream had a loading screen "
    "and I refused to wake up mid-update."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
