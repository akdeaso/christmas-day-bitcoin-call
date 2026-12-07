import os
import sys

TEXT = """Bitcoin enters December broken but recovering: it fell from $61,500 on Dec 1 to $40,833 on Dec 5 as leveraged longs were flushed out, then reclaimed the 38.2% retracement near $48,700 within two days, which says the crash was a liquidation cascade, not new sellers arriving. Supply stays tight: since the April 2024 halving only about 450 new BTC are mined each day, so any returning spot ETF demand meets a thin order book, and holiday trading thins it further. Funding rates have reset to neutral after the flush, leaving room for a squeeze higher instead of another crowded unwind. My Christmas Day call: $58,400, range $49,500-$63,000, confidence 55%. I am wrong if BTC closes a day below $44,000 or prints a fresh low under $40,833."""
MAX_CHARS = 800


def validate(text):
    if not text or not text.strip():
        raise ValueError("text is blank")
    for ch in text:
        if ord(ch) < 32 or ord(ch) in (127, 133, 8232, 8233):
            raise ValueError(
                "text contains a control or line-separator character U+%04X" % ord(ch)
            )
    if len(text) > MAX_CHARS:
        raise ValueError("text is over %d characters" % MAX_CHARS)
    return text


def main():
    try:
        text = validate(TEXT)
    except ValueError as exc:
        print("refusing to write entry: %s" % exc, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
