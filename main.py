# Write the exact recipe entry to the configured output directory.
import os
from pathlib import Path

destination_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
destination_dir.mkdir(parents=True, exist_ok=True)
(destination_dir / "entry.txt").write_text("Mayo two thick sourdough slices outside, fill with 60g grated sharp cheddar and Gruyère plus Dijon, griddle covered on low 4 minutes a side, rest on a rack 1 minute—no steamed-bottom betrayal.\n", encoding="utf-8")
