"""
Exemplo didático INTENCIONALMENTE VULNERÁVEL (uso exclusivo em laboratório local).
Demonstra SQL Injection por concatenação direta de parâmetros na autenticação.
"""

import sqlite3
from contextlib import closing


def verificar_credenciais(usuario, senha):
    """VERSÃO INSEGURA: concatena entrada do usuário na consulta SQL."""
    with closing(sqlite3.connect("ambiente_lab.db")) as conn:
        sql = (
            "SELECT id, nivel FROM operadores "
            f"WHERE usuario = '{usuario}' AND senha = '{senha}' LIMIT 1"
        )
        linha = conn.execute(sql).fetchone()

    return f"Acesso autorizado ({linha[1]})" if linha else "Acesso negado."
