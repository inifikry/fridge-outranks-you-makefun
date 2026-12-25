import os

LINE = "I dropped your call. The fridge outranks you on this network; it knows what you eat at 2 a.m."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
