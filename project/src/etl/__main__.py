from __future__ import annotations

import argparse
import logging
import sys

from .pipeline import run_pipeline
from .settings import Settings


def _configure_logging(verbosity: int) -> None:
    level = logging.WARNING
    if verbosity == 1:
        level = logging.INFO
    elif verbosity >= 2:
        level = logging.DEBUG

    logging.basicConfig(
        level=level,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="webscraping-etl",
        description="Pipeline ETL (webscraping -> CSV -> Postgres)"
    )
    p.add_argument("--no-truncate", action="store_true", help="não limpa tabelas antes de inserir")
    p.add_argument("-v", "--verbose", action="count", default=0, help="aumenta verbosidade (use -vv)")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    _configure_logging(args.verbose)

    settings = Settings()
    run_pipeline(settings, truncate=not args.no_truncate)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
