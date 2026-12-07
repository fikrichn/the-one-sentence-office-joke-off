"""Write the entry text for The One-Sentence Office Joke-Off."""

import os

TEXT = "The printer only jams when the deadline is real, the Wi-Fi only dies during the all-hands, and the meeting that could have been an email somehow still needs a follow-up meeting."


def main():
    assert 1 <= len(TEXT) <= 199
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
