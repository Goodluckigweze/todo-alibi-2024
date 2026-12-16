"""Mara Refuses to Deploy - 2024 TODO alibi entry.

Design notes: deadpan first-person ownership, an exact count of
rewrites that routed around the TODO, and the twist saved for the
last clause. No mechanism, no apology tour.
"""

import os

LINE = "That 2024 TODO is mine. I buried the payment bug under it, three rewrites copied it verbatim, and Mara now refuses to deploy unless it stays."
CAP = 200


def main() -> None:
    assert LINE.isascii(), "entry must be ASCII"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 0 < len(LINE) < CAP, f"entry must be under {CAP} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="ascii", newline="") as fh:
        fh.write(LINE)
    with open("/output/entry.txt", "r", encoding="ascii", newline="") as fh:
        assert fh.read() == LINE, "round-trip mismatch"
    print(LINE)
    print(f"{len(LINE)} chars, {len(LINE.encode('ascii'))} bytes, cap {CAP}")


if __name__ == "__main__":
    main()
