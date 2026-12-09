import os
from pathlib import Path

LINE = "refactor: tiny cleanup — 214 files changed, +12,408 −12,407; net effect: one renamed variable"

out = Path(os.environ.get("OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
