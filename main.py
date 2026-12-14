"""Write the product-photo prompt formula entry to /output/entry.txt."""
import os

ENTRY = """Template: Studio e-commerce photo of [product + material/color], centered, filling 80% of frame, on [surface] against seamless [background color] backdrop, [45° softbox key light left / fill right], [eye-level/45°/top-down] angle, [85mm, f/8] lens, sharp label, true color, soft shadow, clean premium style; no hands, props, text, reflections.
Example: Studio e-commerce photo of amber glass serum dropper bottle, centered, filling 80% of frame, on pale stone against seamless warm-white backdrop, 45° softbox key light left, fill right, eye-level angle, 85mm, f/8 lens, sharp label, true color, soft shadow, clean premium style; no hands, props, text, reflections."""

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
