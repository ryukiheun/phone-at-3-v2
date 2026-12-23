import os

LINE = "I'm at 3%, so quickly: I loved my charger, I hated your alarms, and those 2 a.m. texts to your ex? You meant every word."


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
