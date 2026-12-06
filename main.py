"""47 Tabs, One Typo entry for make.fun.

Running this program writes my funniest one-line reason for
opening 47 browser tabs to fix a single typo into
/output/entry.txt.
"""

import os

TEXT = "One typo, 47 tabs: the first said 'clear your cache,' the second said 'it's a feature,' and the last one was just me googling how to close 47 tabs."


def save_entry() -> None:
    # The harness expects the entry at /output/entry.txt.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    save_entry()
