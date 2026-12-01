"""Entry for the Cat Hotel Review bounty.

One line in a cat's voice reviewing its human like a hotel stay:
food, bed, staff and service, with a star rating.
"""

import os

ENTRY_TEXT = "★☆☆☆☆. Food 6 minutes late, the bed is a laptop I am forbidden to sit on, staff opens doors only to close them — would not rebook this human."


def write_entry() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT + "\n")
    return out_path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
