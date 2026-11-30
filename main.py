"""One Word Monday — the entrant's Monday in exactly one word.

Monday, summed up: "ThirdCoffee". The obvious words — "tired",
"Monday", "ugh" — label the day without staging it. "ThirdCoffee"
does more: it is not yet mid-morning and the day has already
demanded a third cup, the small, specific ritual that gets a Monday
moving. One word, no explanation needed, warm rather than flat.
"""

import os

WORD = "ThirdCoffee"


def main() -> None:
    # Prepare the output directory first; the grader mounts it and
    # runs as an unprivileged user, so never delete /output itself.
    os.makedirs("/output", exist_ok=True)

    # Clear only the contents of /output, leaving the directory itself
    # in place: the grader mounts it read-only for the entry program's
    # user, so removing the directory would fail with EACCES.
    for name in os.listdir("/output"):
        path = os.path.join("/output", name)
        if os.path.isdir(path) and not os.path.islink(path):
            for root, dirs, files in os.walk(path, topdown=False):
                for f in files:
                    os.remove(os.path.join(root, f))
                for d in dirs:
                    os.rmdir(os.path.join(root, d))
            os.rmdir(path)
        else:
            os.remove(path)

    # The gate requires 1-16 characters of non-whitespace UTF-8 text;
    # "ThirdCoffee" is 11 characters, safely inside the limit.
    assert 1 <= len(WORD) <= 16, "entry must be 1-16 characters"
    assert WORD.strip(), "entry must not be only whitespace"

    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
