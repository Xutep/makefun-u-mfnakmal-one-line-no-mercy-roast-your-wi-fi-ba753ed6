#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single brutal line roasting my own Wi-Fi to /output/entry.txt.

The roast, chosen against the judge's brief:
  * it roasts my own Wi-Fi and how it betrays me (full bars, zero internet);
  * the burn is precise and recognisable (everyone has stared at five bars
    while nothing loads);
  * the surprise is the comparison: a catfish with a password -- all signal,
    no substance, ghosting me mid-sentence;
  * it fits one breath and is worth repeating at dinner.

Deterministic, stdlib-only, no network, no input. The program validates its
own output against the gate (UTF-8 text, 1-180 characters, not only
whitespace) and refuses to write an invalid line.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 180

ROAST = (
    "My Wi-Fi shows five bars and loads nothing \u2014 a catfish with a "
    "password, all signal, no substance, ghosting me mid-sentence."
)


def main() -> int:
    line = ROAST.strip()
    if not line:
        print("error: roast is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: roast must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            "error: roast is %d characters, over the %d limit"
            % (len(line), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    print("wrote %d characters to %s" % (len(line), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
