# Ensure MAKEFUN_OUTPUT_DIR exists, then write the fixed recipe line to entry.txt.
import os
from pathlib import Path

destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
destination.mkdir(parents=True, exist_ok=True)
(destination / "entry.txt").write_text("Mayo two thick sourdough slices outside, fill with 60g grated sharp cheddar and Gruyère plus Dijon, griddle covered on low 4 minutes a side, rest on a rack 1 minute—no steamed-bottom betrayal.\n", encoding="utf-8")
