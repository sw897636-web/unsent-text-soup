import os
from pathlib import Path

ENTRY = (
    "Mom, it's been nine months and your soup is still in my freezer with "
    "the date in your handwriting, and every time I open it I just move "
    "yours behind the peas and close the door again."
)

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
print(ENTRY)
