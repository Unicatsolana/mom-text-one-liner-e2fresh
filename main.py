"""Write the one-line mom text entry to /output/entry.txt."""

import os

LINE = (
    "Hi honey, it's typing everything I say. Harold stop laughing. "
    "How do I delete Harold. Send. Love, Mom"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
