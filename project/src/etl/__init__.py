"""webscraping_etl_project

Pequeno projeto demonstrativo de ETL:
- extrai tabelas da Wikipedia
- transforma em CSV
- carrega em Postgres

Use: python -m etl
"""

from .pipeline import run_pipeline  # noqa: F401
from .settings import Settings  # noqa: F401
