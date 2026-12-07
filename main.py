"""Write the one-line excuse to /output/entry.txt.

Standard library only. No network, no randomness, no clock.
"""

import os

ENTRY = "The outage was not me \u2014 I only asked the grid for a little more power, and it took that personally."
# One line, no trailing newline: the gate counts 1-180 characters.


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
