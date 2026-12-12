"""Write one loading-screen tip for surviving everyday adult life."""

import os


TIP = "Tip: Save before checking your bank balance; rent has already looted this area."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(TIP)


if __name__ == "__main__":
    main()
