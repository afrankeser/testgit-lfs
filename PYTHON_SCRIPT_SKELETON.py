#!/usr/bin/env python3
"""{{Kurzbeschreibung}}"""
from __future__ import annotations
import argparse, logging, sys, pathlib

def configure_logging(level: str = "INFO") -> None:
    logging.basicConfig(
        level=getattr(logging, level.upper(), logging.INFO),
        format="%(asctime)s %(levelname)s %(name)s — %(message)s",
    )

def parse_args(argv=None):
    p = argparse.ArgumentParser(description="{{Kurzbeschreibung}}")
    p.add_argument("--input", type=pathlib.Path, help="Input directory/file")
    p.add_argument("--output", type=pathlib.Path, help="Output directory/file")
    p.add_argument("--log-level", default="INFO", help="DEBUG/INFO/WARNING/ERROR")
    p.add_argument("--dry-run", action="store_true")
    return p.parse_args(argv)

def main(argv=None) -> int:
    args = parse_args(argv)
    configure_logging(args.log_level)
    log = logging.getLogger("tool")

    log.info("Starting (dry_run=%s)", args.dry_run)
    # TODO: implement logic
    log.info("Done")
    return 0

if __name__ == "__main__":
    sys.exit(main())
