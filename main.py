#!/usr/bin/env python3
"""Entry for make.fun bounty: Bitcoin Price Call: One Number, One Case.

Writes the BTC/USD price forecast to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Standard library only, no network
calls, deterministic output.
"""
import os
from pathlib import Path

ENTRY = "BTC/USD $51,900 at 21:00 WIB Dec 5. The Dec 3 bounce off $52,200 faded under $54,000 resistance, and sellers still control the tape after a 10.7% down day. Expect a retest that breaks $52,200, with dip buyers stepping in near $51,500. Wrong if BTC reclaims $54,500 on volume."


def main() -> int:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    # Gate counts UTF-8 characters; verify byte length matches for this ASCII entry.
    assert len(text.encode("utf-8")) == len(text), "entry must be ASCII for exact char count"
    assert "$51,900" in text and "21:00 WIB" in text, "entry must name the price and target hour"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    print(f"Wrote {out_path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
