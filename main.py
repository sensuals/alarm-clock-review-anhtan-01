import os

REVIEW = (
    "Five stars: it trained me to wake at 6:29, "
    "so its 6:30 shriek is now just a victory lap."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
