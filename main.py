import os

ENTRY = (
    "BTC $50,420 on Friday, Dec 18: dealer hedging into weekly expiry pulls "
    "price toward max pain above spot; Fed-hike sellers cap it below the pin."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
