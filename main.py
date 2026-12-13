#!/usr/bin/env python3
"""Entry for make.fun's "Bitcoin Next Friday: One Number, One Reason".

One sharp line: a single BTC USD number for next Friday + one reason.
Writes /output/entry.txt.
"""

import os

ENTRY = (
    "BTC $91,500 next Friday: steady spot-ETF inflows meet thin "
    "year-end books and Friday options expiry pinning price just "
    "under $92k resistance."
)


def main() -> None:
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as fh:
        fh.write(ENTRY)


if __name__ == '__main__':
    main()
