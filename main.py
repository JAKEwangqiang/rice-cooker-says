"""What Your Rice Cooker Has Been Waiting to Say.

One line in the voice of the rice cooker, the appliance that has
watched the kitchen for years and finally gets to speak.
"""

import os


def line():
    """Return the rice cooker's line."""
    # Ten thousand pots. One confession.
    return "After ten thousand pots of rice, I am speaking up: the keep-warm light has been judging you for years."


def entry_length():
    """Return the entry's character count for the gate cap check."""
    return len(line())


def main():
    """Print the entry and write it to /output/entry.txt."""
    text = line()
    print(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
