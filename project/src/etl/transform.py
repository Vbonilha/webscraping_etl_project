from __future__ import annotations

import logging
from pathlib import Path
from io import StringIO

import pandas as pd


logger = logging.getLogger(__name__)


def _read_first_html_table(path: Path) -> pd.DataFrame:
    html = path.read_text(encoding="utf-8", errors="ignore")
    tables = pd.read_html(StringIO(html))  # <- ESSENCIAL
    return tables[0]


def transform_ifrs_table(input_html: Path, output_csv: Path) -> pd.DataFrame:
    """Transforma a tabela IFR (fatalidade por faixa etária) e salva como CSV."""
    df = _read_first_html_table(input_html)

    # Tentativa de normalização (a Wikipedia pode mudar nomes)
    # Esperado: 2 colunas (grupo etário e IFR)
    if df.shape[1] < 2:
        raise ValueError(f"Tabela IFR inesperada (colunas={df.shape[1]}) em {input_html}")

    df = df.iloc[:, :2].copy()
    df.columns = ["age_group", "ifr"]

    output_csv.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_csv, index=False)
    logger.info("IFRs CSV gerado em: %s (%d linhas)", output_csv, len(df))
    return df


def transform_variants_table(input_html: Path, output_csv: Path) -> pd.DataFrame:
    """Transforma a tabela de 'Variants of Concern' e salva como CSV."""
    df = _read_first_html_table(input_html)

    # Esperado: 5 colunas
    if df.shape[1] < 5:
        raise ValueError(
            f"Tabela Variants inesperada (colunas={df.shape[1]}) em {input_html}"
        )

    df = df.iloc[:, :5].copy()
    df.columns = ["name", "lineage", "detected", "countries", "priority"]

    # Tipos
    df["countries"] = pd.to_numeric(df["countries"], errors="coerce")

    output_csv.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_csv, index=False)
    logger.info("Variants CSV gerado em: %s (%d linhas)", output_csv, len(df))
    return df
