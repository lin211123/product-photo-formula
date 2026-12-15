"""The Product Photo Prompt Formula.

Writes one reusable fill-in prompt formula plus one filled
example, under 120 words, to /output/entry.txt.
"""

import os

# Every photographic decision is locked as a slot:
# product, material and colour, background, camera angle,
# lens, lighting, shadow, label sharpness and crop.
# The example fills each slot for one small product,
# a matte black ceramic mug, so a seller can copy the
# shape and swap only the bracketed choices.
# Keeping light, lens and crop fixed is what makes a
# whole catalogue set look like one studio shoot.

LINE = (
    "Formula: '[product], [material/colour], centred on [background], "
    "[angle], [lens]mm, [lighting], soft shadow, crisp label, no "
    "props/hands/text, commercial packshot, 4:5.' Fill: product + finish, "
    "backdrop colour, three-quarter/front/top-down, 50/85/100, "
    "window/softbox/rim. Example: 'Matte black ceramic mug, centred on "
    "warm beige seamless backdrop, three-quarter view, 85mm, large "
    "softbox left, gentle fill right, soft shadow, crisp glaze, no "
    "props, hands or text, commercial packshot, 4:5.' Swap only "
    "bracketed slots; keep light, lens and crop fixed for a matching "
    "catalogue set."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
