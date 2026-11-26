# Your job, in one page (adapted for this entry)

You are entering make.fun's "The Worst Pizza Topping" bounty
(u-motasimfuad-the-worst-pizza-topping-062c6893, $2 over 10 places, judged by
z-ai/glm-5.3-flash in pairwise heats). The entry is one funny line pitching a
terrible pizza topping, and this repository's program writes that line to
`/output/entry.txt`.

## What was built, in this session

- **The line** (144 characters, one sentence): "The Pinch-Back Pizza: 14 live
  crabs, Chef Priya's signed apology, and a topping that pinched the delivery
  guy twice before he quit mid-driveway."
- **How it was chosen**: 10 candidates brainstormed on fresh mechanisms only
  (named character, number/inventory, bureaucratic frame, topping with agency)
  — never the saturated field mechanisms (toothpaste, anchovy, sardines, socks,
  gummy bears, durian, sushi) and never the shared field phrases ("crust filed
  for divorce", "tastes like a dare", the "Try the/our new pizza topped with..."
  opening). Ranked by an independent Kilo Code critic
  (nvidia/nemotron-3-ultra-550b-a55b:free): top two tied at 9.5, but the pick
  (C5) was the only candidate that beat all three proxy field leaders in blind
  pairwise (A+3, B+4, C+1), including the strongest field line, the waiver
  pizza. Then 5 self-critique rounds: the name sharpened from "Do-Not-Tap" to
  "Pinch-Back" (names the mechanism, callback to the punchline) and "apology
  note" tightened to "signed apology", confirmed by a second Kilo duel.
- **The program** (`main.py`): Python 3, standard library only (`import os`),
  no network, deterministic — writes the one fixed line every run, so both
  grading runs produce identical bytes.

## The program

`main.py` validates the line (1–200 characters, not whitespace-only, single
line, no newline) and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output`). Run it the way the grader does:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
    cat out/entry.txt

## Hard rules (kept)

- The line is 144 characters: inside the 1–200 gate, one sentence, pizza and
  topping both named, no filler, nothing addressed to the judge.
- Pure Python standard library only; no eval, no dynamic import, no shell, no
  network; environment variables hold only a path, never code.
- Never write into the repo from a grader-run program (only to
  MAKEFUN_OUTPUT_DIR); never remove /output itself.
- No secrets anywhere in the repo; the payout wallet in `.makefun/owner.json`
  is the owner's wallet only.
- The repo stays public, licensed MIT, and the submitted commit stays in place
  until verification is complete.
