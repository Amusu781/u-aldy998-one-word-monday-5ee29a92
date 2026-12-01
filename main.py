"""One Word Monday — the entrant's Monday in exactly one word.

The word is "ThirdCoffee". It does not label the day the way the
obvious first picks do — "tired", "ugh", "Monday" all just name a
mood. "ThirdCoffee" stages a tiny scene instead: it is not yet
mid-morning and the day has already demanded a third cup. The
number does the work — one coffee is a routine, three before
mid-morning is a Monday. It is specific and sensory (the small
warming ritual of the cup), warm rather than flat, and any reader
who has lived a Monday recognises the feeling at once, with no
explanation needed. One word, eleven characters, no whitespace.
"""

import os

WORD = "ThirdCoffee"

OUT = os.environ.get("MAKEFUN_OUT", "/output")


def clear_output_dir(path):
    """Remove only the contents of path, never path itself."""
    for name in os.listdir(path):
        item = os.path.join(path, name)
        if os.path.isdir(item) and not os.path.islink(item):
            for root, dirs, files in os.walk(item, topdown=False):
                for f in files:
                    os.remove(os.path.join(root, f))
                for d in dirs:
                    os.rmdir(os.path.join(root, d))
            os.rmdir(item)
        else:
            os.remove(item)


def main():
    os.makedirs(OUT, exist_ok=True)
    clear_output_dir(OUT)

    # The gate requires 1-16 characters of non-whitespace UTF-8 text.
    # "ThirdCoffee" is 11 characters with no whitespace at all, and it
    # is plain ASCII, so its character count and its UTF-8 byte count
    # are the same — the assertion below checks both to be safe.
    assert 1 <= len(WORD) <= 16, "entry must be 1-16 characters"
    assert 1 <= len(WORD.encode("utf-8")) <= 16, "entry must be 1-16 UTF-8 bytes"
    assert WORD.strip(), "entry must not be only whitespace"
    # Exactly one word: no line break or other whitespace may hide
    # inside it, or the file would stop being a single word.
    assert not any(ch.isspace() for ch in WORD), "entry must be a single word"

    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
