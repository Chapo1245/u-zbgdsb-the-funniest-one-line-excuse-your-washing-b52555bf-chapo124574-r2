import os

LINE = (
    "I survived your bleach, your zipper teeth and the bra hooks you never "
    "bag, so the navy ankle sock stuck in my drain hose is not theft, "
    "it's hazard pay."
)


def main():
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
