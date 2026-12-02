#!/usr/bin/env python3
"""Midnight Brown-Butter Honey Toast -- make.fun "The Midnight Toast
Recipe Contest" entry (Account A / overtheraa).

Writes one short toast recipe to /output/entry.txt (overridable with
OUTPUT_PATH for local testing).

The recipe is rendered from the tables below and self-verified before
writing, mirroring the sealed gate:

* exactly one slice of bread, at most four ordinary pantry ingredients
* output is UTF-8 text of 1..600 characters, not only whitespace

Deterministic, no network, no secrets, no model calls: the same input
always writes the same bytes.
"""

import os
import sys

TITLE = "Midnight Brown-Butter Honey Toast"

BREAD = "one thick slice of white bread"

# (ingredient, quantity) -- four ordinary pantry staples, no more.
PANTRY = [
    ("salted butter", "1 tbsp"),
    ("runny honey", "1 tbsp"),
    ("cinnamon", "a pinch"),
    ("flaky sea salt", "a pinch"),
]

HOOK = "four pantry staples, three minutes."

STEPS = [
    "Toast the bread until deeply golden, crackling at the edges.",
    "While it toasts, melt 1 tbsp salted butter in a small pan until it "
    "foams, turns nutty-brown and smells like toffee.",
    "Brush it over the hot toast so it soaks into every pore.",
    "Drizzle 1 tbsp runny honey in ribbons, dust with a pinch of "
    "cinnamon, and finish with a pinch of flaky sea salt.",
]

FINISH = (
    "Sweet, salty, buttery: the crust shatters, the crumb turns to "
    "honeyed custard. Eat it at once, over the sink, while the butter "
    "still crackles."
)


def build_text() -> str:
    assert len(PANTRY) <= 4, f"at most four pantry ingredients, got {len(PANTRY)}"
    header = f"{TITLE} \u2014 {BREAD}, {HOOK}"
    body = " ".join(STEPS)
    return "\n\n".join([header, body, FINISH])


def main() -> int:
    text = build_text()
    encoded = text.encode("utf-8")
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 600, f"entry is {len(text)} chars, gate is 1..600"
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {out_path}: {len(text)} chars, {len(encoded)} bytes")
    print(f"bread: {BREAD}; pantry ingredients: {len(PANTRY)}")
    print("gate check: OK (1..600 chars, non-blank UTF-8)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
