#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single exact BTC/USDT daily-close call for 00:00 UTC on
2026-12-07 (the day after the entry deadline) to /output/entry.txt.

Call basis (checked 2026-12-06 ~02:15 UTC): BTC/USDT was trading near
$43,700 on Binance after a violent flush to $40,832 intraday on Dec 6,
with the Dec 5 daily close at $45,028. The call below is $44,850.
"""

import os

ENTRY = (
    "$44,850. After buyers defended the intraday flush low, the bounce "
    "is retracing toward the Dec 5 daily close, so the close lands just "
    "under it."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    # Exactly one price number: no ranges, no second call.
    import re

    prices = re.findall(r"\$[\d,]+", text)
    assert prices == ["$44,850"], f"expected one price, found {prices}"
    assert "-" not in text.split(".")[0].replace("$44,850", ""), "no range allowed"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
