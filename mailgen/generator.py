"""Deprecated entrypoint.

This repository no longer contains any account-generation logic.
Use the generic, config-driven automation runner instead:

  python -m mailgen --config examples/sample_actions.json
"""

from __future__ import annotations

import sys


def main() -> int:
    sys.stderr.write(
        "generator.py has been deprecated and its previous behavior was removed.\n"
        "Use: python -m mailgen --config examples/sample_actions.json [--execute]\n"
    )
    return 2


if __name__ == "__main__":
    raise SystemExit(main())