"""
Versão CORRIGIDA para validação em laboratório local.
Mitiga SQL Injection com consulta parametrizada, validação de entrada e erro seguro.
"""

import sqlite3
from contextlib import closing


def verificar_credenciais(usuario, senha):
    """VERSÃO SEGURA: separa instrução SQL de dados via placeholders (?)."""
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso negado."

    usuario_limpo = usuario.strip()
    if not usuario_limpo or not senha:
        return "Acesso negado."

    try:
        with closing(sqlite3.connect("ambiente_lab.db")) as conn:
            linha = conn.execute(
                "SELECT id, nivel FROM operadores "
                "WHERE usuario = ? AND senha = ? LIMIT 1",
                (usuario_limpo, senha),
            ).fetchone()
    except sqlite3.Error:
        return "Falha temporária na validação."

    return f"Acesso autorizado ({linha[1]})" if linha else "Acesso negado."
