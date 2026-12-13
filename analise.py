import sqlite3
import pandas as pd

conn = sqlite3.connect("producao.db")

query = """
SELECT
    linha_montagem,
    SUM(quantidade_produzida) AS total_produzido,
    SUM(refugo) AS total_refugo
FROM producao
GROUP BY linha_montagem
"""

df = pd.read_sql_query(query, conn)
df["taxa_refugo_pct"] = (df["total_refugo"] / df["total_produzido"] * 100).round(2)
df = df.sort_values(by="taxa_refugo_pct", ascending=False)

print(df.to_string(index=False))
df.to_csv("relatorio_refugo.csv", index=False)

conn.close()# Aguardando instruções.
