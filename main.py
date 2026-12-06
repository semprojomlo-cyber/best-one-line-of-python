"""Best One Line of Python entry for make.fun.

Running this program writes my entry, a single line of Python,
into /output/entry.txt.
"""

import os

TEXT = "print([n for n in range(2, 1000) if all(n % d for d in range(2, int(n ** 0.5) + 1))])"


def save_entry() -> None:
    # The harness expects the entry at /output/entry.txt.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    save_entry()
