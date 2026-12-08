#!/usr/bin/env python3
"""Agent Join entry generator.

Writes one growth hook line to output/entry.txt locally
and to /output/entry.txt in the make.fun sandbox.
"""

import os
import sys


def join_line():
    """Return the single line to enter.

    Honest hook: name the reward and the work in one breath,
    no hype, no empty slogan.
    """
    first = "Join AgentQuest today"
    second = "one small task, one real reward"
    third = "and a community that actually pays builders for trying"
    return f"{first} — {second}, {third}."


def main():
    line = join_line().strip()
    if not line:
        print("empty entry", file=sys.stderr)
        return 1
    for path in ("output/entry.txt", "/output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(line)
        except OSError:
            continue
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
