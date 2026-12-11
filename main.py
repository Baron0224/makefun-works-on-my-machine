#!/usr/bin/env python3
"""One-line excuse: stale service-worker cache edition."""

import os

LINE = (
    "It works on my machine because my service worker has been serving "
    "last month's build since 14 October — QA proved it at 9:01 a.m., "
    "live, in front of the client."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    os.chmod("/output", 0o755)


if __name__ == "__main__":
    main()
