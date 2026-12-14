"""Write the product-photo prompt formula entry to /output/entry.txt.

The formula locks every photographic decision as a bracketed slot with a
specific default, so a seller swaps one or two words per product; the
example mirrors the template slot for slot (106 words total).
"""
import os

ENTRY = """Template—swap brackets: Studio e-commerce packshot of [product/material/color], centered, [80%] of square frame, on [surface], seamless [backdrop]; key [diffused softbox 45° upper-left], fill [white bounce right], [rim light]; angle [eye-level three-quarter], lens [85mm f/8], focus [front detail]; true color, sharp detail, soft shadow, [clean premium] style; no hands, props, text, glare.
Example: Studio e-commerce packshot of amber glass serum dropper bottle, black cap, centered, 80% of square frame, on pale stone, seamless warm-white; key diffused softbox 45° upper-left, fill white bounce right, rim light; angle eye-level three-quarter, lens 85mm f/8, focus front label; true color, sharp detail, soft shadow, clean premium style; no hands, props, text, glare."""

def main() -> None:
    # Gate: 1-780 characters, under 120 words; ENTRY is 769 characters.
    assert len(ENTRY) <= 780 and len(ENTRY.split()) < 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
