"""Writes one line: the text a cat sends its human at 3 A.M.

The cat has done the maths. Four kibbles is not a meal, it is an
insult with a countdown, and the pillow vigil has already lasted
twenty minutes. Diplomacy has failed, so the message escalates
the only way a cat knows how: calmly, and with consequences.
"""

import os

CAT_TEXT = (
    "woke up, checked the bowl: 4 kibbles left. "
    "i have sat by your pillow for 20 minutes. "
    "this is a hostage situation now."
)


def write_entry(output_dir):
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(CAT_TEXT + "\n")
    os.chmod(path, 0o644)
    return path


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(output_dir)


if __name__ == "__main__":
    main()
