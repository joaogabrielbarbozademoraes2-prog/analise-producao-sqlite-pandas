# Pipeline de Análise de Produção — Teste Integrado

Projeto prático para exercitar o fluxo de dados integrando **SQLite + DBeaver**, **Python (`pandas`) + `uv`**, **Cursor** e **Git**.

## Objetivo
Consolidar dados de produção por linha de montagem a partir de um banco SQLite (`producao.db`), calcular a taxa de refugo percentual e exportar um relatório resumido (`relatorio_refugo.csv`).

## Ferramentas Utilizadas
- **Ambiente Python:** `uv` e `pandas`
- **Banco de Dados e Consulta SQL:** SQLite e DBeaver
- **Editor:** Cursor
- **Versionamento:** Git

## Como Executar
1. Instale as dependências do projeto com o `uv`:
   ```bash
   uv sync
   ```
