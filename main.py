"""Entry generator for u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.

Writes the competition entry to /output/entry.txt (override with the
ENTRY_OUTPUT environment variable). Python 3 standard library only,
deterministic: the same input always produces the same bytes.
"""

import os

ENTRY = "ETH $2,780 tomorrow. BTC is holding $43,200 after a ~28% weekly crash, and the panic sellers are exhausted: the Dec 6 range shows buyers stepping in at every dip below $41k. ETH/BTC is stabilising instead of bleeding, so ETH tracks BTC's base-building, not its fear. Expect a slow grind up as shorts cover into the $2,800 magnet, with no fresh catalyst needed beyond BTC refusing to break down. Wrong if ETH closes below $2,650: that breaks the stabilisation thesis and opens $2,400."

MAX_CHARS = 600


def self_check():
    """Enforce the kit gate on ENTRY before writing anything."""
    if not isinstance(ENTRY, str):
        raise ValueError("ENTRY must be a string")
    ENTRY.encode("utf-8")  # raises if not valid UTF-8-encodable text
    if ENTRY != ENTRY.strip():
        raise ValueError("ENTRY has leading or trailing whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("ENTRY must be a single line")
    if "  " in ENTRY:
        raise ValueError("ENTRY contains consecutive spaces")
    # No control characters may hide inside the entry.
    if any(ord(c) < 0x20 or ord(c) == 0x7F for c in ENTRY):
        raise ValueError("ENTRY must not contain control characters")
    # The call must open with its price: "ETH $" followed by digits/commas.
    head = ENTRY.split(" ", 2)[1] if ENTRY.startswith("ETH ") else ""
    if not head.startswith("$") or not head[1:].replace(",", "").isdigit():
        raise ValueError("ENTRY must open with an ETH dollar price call")
    # The scorer gates on the whole file, ENTRY plus the trailing newline.
    content = ENTRY + "\n"
    if not 1 <= len(content) <= MAX_CHARS:
        raise ValueError(
            "entry file would be %d chars, limit is %d" % (len(content), MAX_CHARS)
        )
    if not ENTRY.strip():
        raise ValueError("ENTRY must not be only whitespace")
    return ENTRY


def main():
    text = self_check()
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    if os.path.isdir(out_path):
        raise SystemExit("ENTRY_OUTPUT %r is a directory" % out_path)
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
