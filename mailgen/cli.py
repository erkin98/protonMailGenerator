from __future__ import annotations

import argparse
import logging
from pathlib import Path

from .config import load_config
from .runner import run_actions


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="mailgen",
        description="Config-driven UI automation template (dry-run by default).",
    )
    p.add_argument(
        "--config",
        type=Path,
        default=Path("examples/sample_actions.json"),
        help="Path to JSON config file (default: examples/sample_actions.json).",
    )
    p.add_argument(
        "--execute",
        action="store_true",
        help="Actually execute actions (otherwise dry-run).",
    )
    p.add_argument(
        "--log-level",
        default="INFO",
        choices=["DEBUG", "INFO", "WARNING", "ERROR"],
        help="Logging verbosity.",
    )
    return p


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    logging.basicConfig(
        level=getattr(logging, args.log_level),
        format="%(levelname)s %(message)s",
    )
    log = logging.getLogger("mailgen")

    cfg = load_config(args.config)
    log.info("Loaded config: %s", args.config)
    log.info("Mode: %s", "EXECUTE" if args.execute else "DRY-RUN")

    run_actions(cfg, execute=args.execute, log=log)
    return 0

