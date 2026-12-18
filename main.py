#!/usr/bin/env python3
"""Entry for make.fun bounty u-quiet-pika-28-9142-1-battery-one-line-the-funniest-fd8a2b3f by @piratedyan-02. Deterministic."""
import os
from pathlib import Path
TEXT = "At 1%, I switch to airplane mode, screenshot my maps, and start introducing myself to strangers like it's 1997."
def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
if __name__ == "__main__":
    main()
