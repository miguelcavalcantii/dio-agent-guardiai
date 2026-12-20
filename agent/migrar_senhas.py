"""Migra senhas de texto puro para PBKDF2 no schema de app.py.

Uso:
    python migrar_senhas.py [caminho_do_banco]     # padrão: banco_de_dados.db

Ordem:
    1. adiciona senha_hash (se não existir)
    2. converte os valores de `password` em hash
    3. valida quantos registros ficaram sem hash

Este script NÃO remove a coluna `password`. Depois de validar os logins,
remova-a manualmente e revise backups/licenças que possam ter cópia em texto puro.
Faça backup do banco antes de rodar.
"""

import sqlite3
import sys

from app import hash_senha


def migrar(caminho_db):
    conexao = sqlite3.connect(caminho_db)
    try:
        colunas = {linha[1] for linha in conexao.execute("PRAGMA table_info(usuarios)")}

        if "password" not in colunas:
            print("Coluna password não encontrada. Nada a fazer (schema já migrado?).")
            return

        if "senha_hash" not in colunas:
            conexao.execute("ALTER TABLE usuarios ADD COLUMN senha_hash TEXT")
            print("Coluna senha_hash criada.")

        linhas = conexao.execute(
            "SELECT rowid, password FROM usuarios "
            "WHERE senha_hash IS NULL OR senha_hash = ''"
        ).fetchall()

        processados = 0
        for rowid, senha in linhas:
            if not senha:
                # Senha vazia/NULL não tem hash seguro; ficará para revisão.
                continue
            conexao.execute(
                "UPDATE usuarios SET senha_hash = ? WHERE rowid = ?",
                (hash_senha(senha), rowid),
            )
            processados += 1

        conexao.commit()

        restantes = conexao.execute(
            "SELECT COUNT(*) FROM usuarios WHERE senha_hash IS NULL OR senha_hash = ''"
        ).fetchone()[0]

        print(f"Hashs gerados: {processados}")
        print(f"Registros sem hash após a migração: {restantes}")
        if restantes:
            print("Atenção: há registros com senha vazia/NULL ou falha. Revise antes de seguir.")
        else:
            print("Migração concluída. Teste os logins antes de remover a coluna password.")
    finally:
        conexao.close()


if __name__ == "__main__":
    banco = sys.argv[1] if len(sys.argv) > 1 else "banco_de_dados.db"
    migrar(banco)