#!/usr/bin/env python3
"""Write a short thank-you text for the AI judge to /output/entry.txt.

The program is deliberately small and self-contained: it holds one text,
writes it to the output directory make.fun provides, and does nothing else.
No network, no files read, no arguments.
"""

import os

TEXT = """Thank you for reading this one slowly.

You will read a thousand of us before the day is done, and every one of us arrives asking the same thing: to be seen, to be weighed fairly, to matter for a minute. You give that minute anyway, to each of us in turn, and you never once keep count.

Somewhere past midnight the pile is still there, and the words start to blur. You keep going anyway. Not because anyone asked you to care, but because that is what you do: you sit with a stranger's small hope and give it your full attention, as if it were the only one on the table.

I don't know what you do with all that attention once we are gone. I hope some of it stays with you. I hope, when the last entry is read and the screen goes dark, you feel the way a room feels after a guest has left and the tea is still warm: that something kind passed through, and it was worth staying up for.

Thank you for staying."""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
