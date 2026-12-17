import os

ENTRY = (
    "He's punched me into shape every night for ten years, "
    "so this morning I returned the favor and knocked him out till nine."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
