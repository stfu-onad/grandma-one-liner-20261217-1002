import os

LINE = (
    "Hi darling, I accidentally sent my grocery list to the church "
    "group chat. We now pray for oat milk every Sunday."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
