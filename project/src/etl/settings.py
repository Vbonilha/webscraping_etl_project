from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Settings:
    """Configuração do projeto via variáveis de ambiente."""

    # Pipeline
    data_dir: Path = Path(os.getenv("ETL_DATA_DIR", "data"))
    url: str = os.getenv("ETL_URL", "https://en.wikipedia.org/wiki/COVID-19_pandemic")
    table_ifr_index: int = int(os.getenv("ETL_TABLE_IFR_INDEX", "0"))
    table_variants_index: int = int(os.getenv("ETL_TABLE_VARIANTS_INDEX", "1"))

    # Postgres
    pg_host: str = os.getenv("PGHOST", "localhost")
    pg_port: int = int(os.getenv("PGPORT", "5432"))
    pg_database: str = os.getenv("PGDATABASE", "etl_db")
    pg_user: str = os.getenv("PGUSER", "postgres")
    pg_password: str = os.getenv("PGPASSWORD", "postgres")

    @property
    def raw_dir(self) -> Path:
        return self.data_dir / "raw"

    @property
    def processed_dir(self) -> Path:
        return self.data_dir / "processed"

    def pg_connect_kwargs(self) -> dict:
        return {
            "host": self.pg_host,
            "port": self.pg_port,
            "database": self.pg_database,
            "user": self.pg_user,
            "password": self.pg_password,
        }
