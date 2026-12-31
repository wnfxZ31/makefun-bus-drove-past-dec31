"""Both Arms Means Keep Rolling.

Writes the bus's one-sentence excuse to /output/entry.txt.
Falls back to ./output/entry.txt when /output is not writable
(e.g. running locally outside the judging harness).
"""

import os

EXCUSE = (
    "In my defence, you waved with both arms, which is exactly how the "
    "depot man guides me into my parking bay every night, so like a good "
    "bus I did as I was told and rolled straight past you."
)


def write_entry() -> str:
    for directory in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(EXCUSE + "\n")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    print(write_entry())
