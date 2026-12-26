"""Six Minutes of J.

One funny excuse for waking up after dozing off in a meeting: the
sleeper's forehead has been typing into the shared doc the whole time,
and the result is uncomfortably honest.
"""

import os

LINE = (
    "Sorry, my forehead typed 'jjjjjjjj' into the shared doc for six "
    "minutes — still the most honest status update anyone's given today."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
