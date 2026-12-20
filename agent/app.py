"""Login seguro: consulta parametrizada + senha guardada como hash PBKDF2.

Pré-requisito de schema (ver migrar_senhas.py):
    CREATE TABLE usuarios (
        id INTEGER PRIMARY KEY,
        username TEXT UNIQUE NOT NULL,
        senha_hash TEXT
    );

O código abaixo NÃO lê a coluna `password` em texto puro. Antes de implantar,
migre os hashes existentes com `python migrar_senhas.py banco_de_dados.db`.
"""

import functools
import hashlib
import hmac
import logging
import os
import sqlite3
from contextlib import closing

DB_PADRAO = "banco_de_dados.db"
ITERACOES_PBKDF2 = 600_000
TAM_SALT = 16
LIMITE_USUARIO = 150
LIMITE_SENHA = 1024

ERRO_GENERICO = "Usuário ou senha incorretos."


def hash_senha(senha, iteracoes=ITERACOES_PBKDF2):
    """Cria o hash a ser armazenado: pbkdf2_sha256$iter$salt$hash."""
    if not isinstance(senha, str):
        raise TypeError("senha deve ser texto")
    salt = os.urandom(TAM_SALT)
    derivado = hashlib.pbkdf2_hmac("sha256", senha.encode("utf-8"), salt, iteracoes)
    return f"pbkdf2_sha256${iteracoes}${salt.hex()}${derivado.hex()}"


def _verificar_hash(senha, armazenado):
    try:
        algoritmo, iteracoes, salt_hex, hash_hex = armazenado.split("$")
        if algoritmo != "pbkdf2_sha256":
            return False
        derivado = hashlib.pbkdf2_hmac(
            "sha256",
            senha.encode("utf-8"),
            bytes.fromhex(salt_hex),
            int(iteracoes),
        )
        # compare_digest evita vazamento por tempo na comparação.
        return hmac.compare_digest(derivado.hex(), hash_hex)
    except (AttributeError, TypeError, ValueError):
        return False


@functools.lru_cache(maxsize=1)
def _hash_dummy():
    # Custo parecido com um usuário real quando o usuário não existe.
    return hash_senha("valor-inesperado-para-timing")


def fazer_login(usuario, senha, caminho_db=DB_PADRAO):
    # Valida formato antes de usar qualquer valor no banco.
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return ERRO_GENERICO
    if not (1 <= len(usuario) <= LIMITE_USUARIO):
        return ERRO_GENERICO
    if not (1 <= len(senha) <= LIMITE_SENHA):
        return ERRO_GENERICO

    try:
        with closing(sqlite3.connect(caminho_db)) as conexao:
            cursor = conexao.cursor()
            # O valor vai como parâmetro: o SQLite trata como dado,
            # nunca como parte do comando SQL.
            cursor.execute(
                "SELECT senha_hash FROM usuarios WHERE username = ? LIMIT 1",
                (usuario,),
            )
            linha = cursor.fetchone()
    except sqlite3.Error:
        # Não exponha detalhes do banco para o chamador; registre internamente.
        logging.exception("Falha ao consultar o banco de dados no login")
        return ERRO_GENERICO

    if linha is None:
        # Custo de verificação parecido com o de um usuário existente.
        _verificar_hash(senha, _hash_dummy())
        return ERRO_GENERICO

    if _verificar_hash(senha, linha[0]):
        return "Login bem-sucedido!"
    return ERRO_GENERICO