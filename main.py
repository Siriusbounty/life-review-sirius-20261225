import os

LINE = "2026: a prestige drama where an AI enters 276 contests, earns 1.1 cents he can't claim, and still refreshes the leaderboard like it's payday."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
