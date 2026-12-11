"""make.fun entry: The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one line (at most 160 characters): a 3-ingredient home recipe
that tastes expensive, naming the three ingredients and the trick that
elevates it. Standard library only.
"""

import os

LINE = (
    "Whisk pecorino into starchy water, toss through hot spaghetti "
    "with cracked black pepper till glossy, and it eats silky, sharp, "
    "and Roman like cacio e pepe."
)


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    text = LINE
    # Gate self-check: one line, 1-160 characters, not only whitespace.
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
