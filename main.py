import os
from pathlib import Path

TEXT = "Fry one egg in chilli oil until the edges go lacy and crisp, then eat it over hot rice with a splash of soy sauce."


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT)


if __name__ == "__main__":
    main()
