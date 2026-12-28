import os
from pathlib import Path


ENTRY = (
    "Mayo two thick sourdough slices outside, fill with 60g grated sharp cheddar "
    "and Gruyère plus Dijon, griddle covered on low 4 minutes a side, rest on a "
    "rack 1 minute—no steamed-bottom betrayal."
)

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
