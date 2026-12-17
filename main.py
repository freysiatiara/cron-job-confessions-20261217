"""Cron Job Confessions: write one 140-character excuse line."""

import os

LINE = (
    "I read the Monthly plan's fine print as 'renews every minute, "
    "cancellation monthly.' Your unsubscribe link is in email #43,200."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
