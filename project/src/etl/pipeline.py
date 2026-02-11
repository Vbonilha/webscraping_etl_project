from __future__ import annotations

import logging
from dataclasses import dataclass
from pathlib import Path

from .extract import fetch_wikipedia_tables
from .load import load_ifrs, load_variants
from .settings import Settings
from .transform import transform_ifrs_table, transform_variants_table


logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class PipelineOutputs:
    ifrs_csv: Path
    variants_csv: Path


def run_pipeline(settings: Settings, *, truncate: bool = True) -> PipelineOutputs:
    # Garantir diretórios
    settings.raw_dir.mkdir(parents=True, exist_ok=True)
    settings.processed_dir.mkdir(parents=True, exist_ok=True)

    logger.info("Iniciando extração")
    fetch_wikipedia_tables(
        settings.url,
        settings.raw_dir,
        table_indices=[settings.table_ifr_index, settings.table_variants_index],
    )

    ifr_html = settings.raw_dir / f"table_{settings.table_ifr_index}.html"
    var_html = settings.raw_dir / f"table_{settings.table_variants_index}.html"

    logger.info("Iniciando transformação")
    ifrs_csv = settings.processed_dir / "ifrs.csv"
    variants_csv = settings.processed_dir / "variants.csv"
    transform_ifrs_table(ifr_html, ifrs_csv)
    transform_variants_table(var_html, variants_csv)

    logger.info("Iniciando carga")
    pg_kwargs = settings.pg_connect_kwargs()
    load_ifrs(ifrs_csv, pg_kwargs, truncate=truncate)
    load_variants(variants_csv, pg_kwargs, truncate=truncate)

    logger.info("Pipeline concluído")
    return PipelineOutputs(ifrs_csv=ifrs_csv, variants_csv=variants_csv)
