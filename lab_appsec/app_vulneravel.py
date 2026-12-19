#!/usr/bin/env python3
"""
EXEMPLO INSEGURO DE LABORATÓRIO — APENAS PARA REVISÃO DEFENSIVA (AppSec).

Este script demonstra um anti-padrão clássico de autenticação em SQLite em memória:
a concatenação direta de entrada do usuário dentro de uma consulta SQL.
NUNCA utilize este padrão em aplicações reais.
"""

from __future__ import annotations

import sqlite3


def criar_banco_em_memoria() -> sqlite3.Connection:
    """Cria um banco SQLite fictício em memória para o laboratório local."""
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()
    cursor.execute(
        "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT UNIQUE, senha TEXT, perfil TEXT)"
    )
    cursor.execute(
        "INSERT INTO usuarios (usuario, senha, perfil) VALUES (?, ?, ?)",
        ("alice", "SenhaForte@Lab2026", "padrao"),
    )
    cursor.execute(
        "INSERT INTO usuarios (usuario, senha, perfil) VALUES (?, ?, ?)",
        ("admin_lab", "Admin@Lab2026!", "administrador"),
    )
    conexao.commit()
    return conexao


def autenticar_vulneravel(conexao: sqlite3.Connection, usuario: str, senha: str) -> bool:
    """Anti-padrão (CWE-89): concatenação direta de entrada na query SQL."""
    consulta = (
        "SELECT id, usuario, perfil FROM usuarios "
        f"WHERE usuario = '{usuario}' AND senha = '{senha}'"
    )
    cursor = conexao.cursor()
    resultado = cursor.execute(consulta).fetchone()
    return resultado is not None


if __name__ == "__main__":
    conn = criar_banco_em_memoria()
    print("=== Laboratório Local AppSec (Versão Vulnerável) ===")
    print("Uso destinado exclusivamente à revisão de código em aula.")
    usuario_in = input("Usuário: ")
    senha_in = input("Senha: ")
    if autenticar_vulneravel(conn, usuario_in, senha_in):
        print("[RESULTADO] Autenticação aceita.")
    else:
        print("[RESULTADO] Credenciais inválidas.")
    conn.close()
