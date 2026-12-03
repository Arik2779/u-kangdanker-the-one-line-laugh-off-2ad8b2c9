"""The One-Line Laugh-Off entry.

Prints exactly one original one-liner to stdout and writes the same
text to /output/entry.txt (MAKEFUN_OUTPUT_DIR), as the program/v1
harness requires. Deterministic, no input, no network, no dependencies.
"""

import os

JOKE = "I asked Siri to tell me a joke, and she just read my bank balance out loud."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)
    # The grader reads /output as another user: make it world-readable.
    os.chmod(os.path.join(output_dir, "entry.txt"), 0o644)
    print(JOKE)


if __name__ == "__main__":
    main()
