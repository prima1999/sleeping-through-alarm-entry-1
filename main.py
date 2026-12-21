import os

# The dreamt routine, in three beats, payoff last.
BEATS = [
    "My alarm rang, but I'd already dreamt the whole routine —",
    "shower, commute, desk —",
    "so I stayed in bed rather than do it all twice.",
]


def main():
    os.makedirs("/output", exist_ok=True)
    muttered_excuse = " ".join(BEATS)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(muttered_excuse + "\n")


if __name__ == "__main__":
    main()
