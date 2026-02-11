from __future__ import annotations

import logging
from pathlib import Path

import requests
from bs4 import BeautifulSoup


logger = logging.getLogger(__name__)


DEFAULT_HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; webscraping-etl/1.0)"
}


def fetch_wikipedia_tables(
    url: str,
    output_dir: Path,
    table_indices: list[int],
    *,
    timeout_s: int = 30,
) -> list[Path]:
    """Baixa a página e salva apenas as tabelas necessárias.

    Args:
        url: URL a ser raspada.
        output_dir: Diretório onde os HTMLs serão salvos.
        table_indices: Índices (0-based) das tabelas 'wikitable' para salvar.
        timeout_s: Timeout do request.

    Returns:
        Lista de paths criados.
    """
    output_dir.mkdir(parents=True, exist_ok=True)

    logger.info("Baixando página: %s", url)
    resp = requests.get(url, headers=DEFAULT_HEADERS, timeout=timeout_s)
    resp.raise_for_status()

    soup = BeautifulSoup(resp.text, "html.parser")
    tables = soup.find_all("table", {"class": "wikitable"})

    logger.info("Encontradas %d tabelas com class=wikitable", len(tables))

    created: list[Path] = []
    for idx in table_indices:
        if idx < 0 or idx >= len(tables):
            raise IndexError(
                f"Índice de tabela inválido: {idx}. "
                f"A página possui {len(tables)} tabelas 'wikitable'."
            )

        path = output_dir / f"table_{idx}.html"
        path.write_text(str(tables[idx]), encoding="utf-8")
        created.append(path)
        logger.info("Tabela %d salva em: %s", idx, path)

    return created
