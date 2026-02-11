from __future__ import annotations

import logging
from pathlib import Path

import pandas as pd
import psycopg2
from psycopg2.extras import execute_values


logger = logging.getLogger(__name__)


def _connect(pg_kwargs: dict):
    return psycopg2.connect(**pg_kwargs)


def load_ifrs(csv_path: Path, pg_kwargs: dict, *, truncate: bool = True) -> int:
    df = pd.read_csv(csv_path)
    records = list(df.itertuples(index=False, name=None))

    create_sql = """
    CREATE TABLE IF NOT EXISTS ifrs (
        age_group TEXT PRIMARY KEY,
        ifr TEXT
    );
    """

    with _connect(pg_kwargs) as conn:
        with conn.cursor() as cur:
            cur.execute(create_sql)
            if truncate:
                cur.execute("TRUNCATE TABLE ifrs")

            execute_values(
                cur,
                "INSERT INTO ifrs (age_group, ifr) VALUES %s",
                records,
            )

    logger.info("Carregado ifrs: %d linhas", len(records))
    return len(records)


def load_variants(csv_path: Path, pg_kwargs: dict, *, truncate: bool = True) -> int:
    df = pd.read_csv(csv_path)
    records = list(df.itertuples(index=False, name=None))

    create_sql = """
    CREATE TABLE IF NOT EXISTS variants (
        name TEXT NOT NULL,
        lineage TEXT,
        detected TEXT,
        countries INTEGER,
        priority TEXT,
        CONSTRAINT variants_pk PRIMARY KEY (name, lineage)
    );
    """

    with _connect(pg_kwargs) as conn:
        with conn.cursor() as cur:
            cur.execute(create_sql)
            if truncate:
                cur.execute("TRUNCATE TABLE variants")

            execute_values(
                cur,
                "INSERT INTO variants (name, lineage, detected, countries, priority) VALUES %s",
                records,
            )

    logger.info("Carregado variants: %d linhas", len(records))
    return len(records)
