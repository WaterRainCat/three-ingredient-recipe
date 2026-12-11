#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive — entry generator.

Writes one original 3-ingredient home recipe line to ``entry.txt`` inside
the output directory named by the ``MAKEFUN_OUTPUT_DIR`` environment
variable (default ``/output``).

Python 3.13, standard library only. Output is deterministic: the same
bytes on every run.

The recipe: three ordinary ingredients — thick-cut salmon, butter, lemon —
and one small trick: brown the butter in the pan and baste the fillet with
it as it cooks. Skin-down searing gives glass-crisp skin; the lemon goes on
at the very end so it stays bright. The result reads like the bistro's
$38 plate, cooked in one pan at home.
"""

import os
import sys
from pathlib import Path

RECIPE = (
    "Sear thick-cut salmon skin-down in brown butter until the skin "
    "shatters, baste, squeeze lemon over — bistro-crisp, blushing, "
    "a $38 plate from one pan."
)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    text = RECIPE
    if not (1 <= len(text) <= 160) or not text.strip() or "\n" in text:
        print(f"recipe length {len(text)} out of range 1-160", file=sys.stderr)
        return 1
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
