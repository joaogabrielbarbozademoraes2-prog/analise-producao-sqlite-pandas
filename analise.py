from pathlib import Path
import sqlite3
import pandas as pd

# Caminho absoluto para evitar problemas dependendo de onde o comando for rodado
db_path = Path(__file__).resolve().parent / "producao.db"
saida_csv = Path(__file__).resolve().parent / "relatorio_refugo.csv"

# 1. Conecta ao banco SQLite e lê a view já pronta
with sqlite3.connect(db_path) as conn:
    df = pd.read_sql_query(
        """
        SELECT
            linha_montagem,
            total_produzido,
            total_refugo,
            taxa_refugo_pct,
            status_refugo
        FROM vw_classificacao_refugo
        ORDER BY taxa_refugo_pct DESC
        """,
        conn,
    )

# 2. Exibe o resumo no terminal e salva o CSV atualizado
print(df.to_string(index=False))
df.to_csv(saida_csv, index=False)