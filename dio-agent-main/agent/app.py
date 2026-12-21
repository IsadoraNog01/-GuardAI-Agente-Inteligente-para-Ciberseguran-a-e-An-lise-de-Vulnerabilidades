import sqlite3
from contextlib import closing


DB_PATH = "banco_de_dados.db"


def fazer_login(usuario: str, senha: str) -> str:
    """Confere as credenciais sem interpolar dados na consulta SQL."""
    query = """
        SELECT 1
        FROM usuarios
        WHERE username = ? AND password = ?
        LIMIT 1
    """

    # Os valores são enviados separadamente; nunca concatenar/interpolar
    # usuario ou senha no texto da consulta.
    with closing(sqlite3.connect(DB_PATH)) as conexao:
        resultado = conexao.execute(query, (usuario, senha)).fetchone()

    return "Acesso Permitido" if resultado else "Acesso Negado"