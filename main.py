"""Christmas Day Bitcoin Call — make.fun entry program.

Writes a short, evidence-led Bitcoin outlook (737 characters) that ends in a
concrete Christmas Day 2026 price call to ``entry.txt`` in the output
directory (``$MAKEFUN_OUTPUT_DIR``, falling back to ``/output``).

Usage:
    python3 main.py            write the entry file (default)
    python3 main.py --selftest validate the text and print its length only
"""

import os
import sys

TEXT = """Bitcoin enters December broken but recovering: it fell from $61,500 on Dec 1 to $40,833 on Dec 5 as leveraged longs were flushed out, then reclaimed the 38.2% retracement near $48,700 within two days, which says the crash was a liquidation cascade, not new sellers arriving. Supply stays tight: since the April 2024 halving only about 450 new BTC are mined each day, so any returning spot ETF demand meets a thin order book, and holiday trading thins it further. Funding rates have reset to neutral after the flush, leaving room for a squeeze higher instead of another crowded unwind. My Christmas Day call: $58,400, range $49,500-$63,000, confidence 55%. I am wrong if BTC closes a day below $44,000 or prints a fresh low under $40,833."""
MAX_CHARS = 800

# Code points that must never appear in the entry: C0 controls, DEL, NEL,
# and the Unicode line/paragraph separators (they would break the
# single-paragraph format the scorer expects).
FORBIDDEN_CODEPOINTS = frozenset([127, 133, 8232, 8233])


def check_blank(text):
    """Reject empty or whitespace-only text."""
    if not text or not text.strip():
        raise ValueError("text is blank")


def check_characters(text):
    """Reject control characters and Unicode line/paragraph separators."""
    for ch in text:
        code = ord(ch)
        if code < 32 or code in FORBIDDEN_CODEPOINTS:
            raise ValueError(
                "text contains a control or line-separator character U+%04X" % code
            )


def check_length(text):
    """Reject text longer than the competition's character limit."""
    if len(text) > MAX_CHARS:
        raise ValueError("text is over %d characters" % MAX_CHARS)


def validate(text):
    """Run every check; return the text unchanged when it passes."""
    check_blank(text)
    check_characters(text)
    check_length(text)
    return text


def selftest():
    """Validate TEXT without writing anything; print its character count."""
    try:
        validate(TEXT)
    except ValueError as exc:
        print("selftest failed: %s" % exc, file=sys.stderr)
        return 1
    print("selftest ok: %d characters (limit %d)" % (len(TEXT), MAX_CHARS))
    return 0


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if args == ["--selftest"]:
        return selftest()
    if args:
        print("usage: main.py [--selftest]", file=sys.stderr)
        return 2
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
