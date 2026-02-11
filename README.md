# Webscraping ETL (Wikipedia → CSV → Postgres)

Projeto simples para demonstrar um pipeline ETL:
1. **Extract**: baixa uma página e salva as tabelas `wikitable` escolhidas em `data/raw/`
2. **Transform**: normaliza as tabelas e gera CSVs em `data/processed/`
3. **Load**: cria tabelas no Postgres e faz **bulk insert**

## Estrutura

- `src/etl/` — pacote principal (extract/transform/load/pipeline)
- `data/` — diretório de execução (ignorando no Git)
- `sample_data/` — exemplos que podem ficar versionados

## Requisitos

- Python 3.10+
- Postgres (local ou via Docker)

## Como rodar

### 1) Subir o Postgres via Docker (recomendado)

Crie um `.env` a partir de `.env.example` e depois:

```bash
docker compose up -d
```

### 2) Instalar dependências

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/Mac: source .venv/bin/activate

pip install -r requirements.txt
```

### 3) Executar o pipeline

```bash
python -m etl -v
```

Por padrão ele **trunca** as tabelas antes de inserir. Para não limpar:

```bash
python -m etl --no-truncate -v
```

## Configuração (variáveis de ambiente)

Veja `.env.example`. Principais:

- `ETL_URL` — URL para extrair
- `ETL_TABLE_IFR_INDEX` e `ETL_TABLE_VARIANTS_INDEX` — índices (0-based) dentro das `wikitable`
- `PGHOST`, `PGPORT`, `PGDATABASE`, `PGUSER`, `PGPASSWORD` — Postgres

## Notas de design

- **Credenciais** não ficam hardcoded no código.
- O load usa `psycopg2.extras.execute_values` (bulk insert), muito mais rápido que iterar linha a linha.
- O diretório `data/` é ignorado no Git; `sample_data/` mantém um exemplo para testes/demonstração.
