"""Lê o CSV de produção industrial e gera o banco SQLite producao.db."""

import sqlite3
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "data" / "producao.csv"
DB_PATH = BASE_DIR / "producao.db"
TABELA = "producao"


def main() -> None:
    df = pd.read_csv(CSV_PATH, parse_dates=["data"])
    with sqlite3.connect(DB_PATH) as conn:
        df.to_sql(TABELA, conn, if_exists="replace", index=False)
    print(f"Banco criado em {DB_PATH} ({len(df)} registros na tabela '{TABELA}').")


if __name__ == "__main__":
    main()
