# Missed-meeting excuse, one sentence only.
import os

LINE = "My calendar invited me, my phone reminded me, and somehow I still chose to water a plant that is plastic."
WORD_LIMIT = 20


def main() -> None:
    if "\n" in LINE:
        raise ValueError("entry must stay on a single line")
    words = LINE.split()
    if not 1 <= len(words) <= WORD_LIMIT:
        raise ValueError(f"entry has {len(words)} words, limit is {WORD_LIMIT}")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")

    print(f"wrote {len(words)} words to /output/entry.txt")


if __name__ == "__main__":
    main()
