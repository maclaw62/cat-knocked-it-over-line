"""The cat's excuse: it did not knock the thing off, it promoted
it to the floor for 3 a.m. appreciation by bare feet.
"""

import os

LINE = (
    "I didn't knock it off - I promoted it to the floor, where "
    "your feet can appreciate it at 3 a.m."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    print(LINE)  # one line, in the cat's own not-sorry voice


if __name__ == "__main__":
    main()
