import os
from pathlib import Path

TEXT = "Crack one egg into leftover fried rice, stir-fry hard for 90 seconds, finish with chilli crisp: diner-level breakfast, zero extra shopping."


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT)


if __name__ == "__main__":
    main()
