from pathlib import Path

ENTRY = "Donut: Santa's tiny spare for Donner—rides in the sleigh's trunk, rated for 50 miles under 50 mph."


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(f"{ENTRY}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
