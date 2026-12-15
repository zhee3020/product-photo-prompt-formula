"""Entry for make.fun: The Product Photo Prompt Formula."""

import os

ENTRY = (
    "Studio product photo of [PRODUCT] on [SURFACE], [ANGLE] view, softbox key "
    "light at 45°, gentle fill, clean [BACKGROUND] backdrop, true-to-life color, "
    "sharp label detail, subtle natural shadow, premium e-commerce style, no "
    "props, no hands, no text overlay. Example: matte black water bottle on pale "
    "stone, three-quarter view, warm white backdrop."
)


def validate(entry: str) -> str:
    assert 1 <= len(entry) <= 780
    return entry


def main() -> None:
    entry = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
