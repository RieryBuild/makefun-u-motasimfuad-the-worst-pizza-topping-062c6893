"""Write the worst-pizza-topping entry to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only (os). Deterministic: the same line every run.
"""

import os

LINE = "The Pinch-Back Pizza: 14 live crabs, Chef Priya's signed apology, and a topping that pinched the delivery guy twice before he quit mid-driveway."

assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
assert LINE.strip(), "line must not be whitespace-only"
assert LINE == LINE.strip(), "line must not start or end with whitespace"
assert all(ord(c) >= 32 for c in LINE), "line must hold no control characters"
assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
assert len(LINE.encode("utf-8")) <= 200, "line must fit the 200-byte gate too"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
