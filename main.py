"""One Image Prompt That Always Works: two lines, 140 characters in all.

Writes the entry to /output/entry.txt (MAKEFUN_OUTPUT_DIR overrides the
output directory for local runs) and prints it. The gate counts the whole
file, so both lines together stay within 140 characters.
"""

import os

PROMPT = (
    "[SUBJECT] in hard side light, off-center, one red object, "
    "deep shadow behind, tight crop, no text"
)
DETAIL = "One red object in the foreground."
ENTRY = PROMPT + "\n" + DETAIL

assert len(PROMPT) <= 140, f"Prompt is {len(PROMPT)} characters; limit is 140."
assert len(ENTRY) + 1 <= 140, f"Entry file is {len(ENTRY) + 1} characters; limit is 140."
assert ENTRY.count("\n") == 1, "Entry must be exactly two lines."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
