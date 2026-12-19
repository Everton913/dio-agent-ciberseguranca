#!/usr/bin/env python3
"""
VERSÃO CORRIGIDA (AppSec) — Consulta parametrizada + hash seguro com salt.

Mitigações aplicadas em relação a app_vulneravel.py:
1. Consulta SQL parametrizada com placeholders '?' (elimina CWE-89 / SQL Injection).
2. Armazenamento de senhas com PBKDF2-HMAC-SHA256 e salt aleatório por usuário.
3. Comparação de hashes em tempo constante com hmac.compare_digest().
"""

from __future__ import annotations

import hashlib
import hmac
import os
import sqlite3

ITERACOES_PBKDF2 = 200_000


def gerar_hash_senha(senha: str, salt: bytes | None = None) -> tuple[str, str]:
    """Gera hash PBKDF2-HMAC-SHA256 e salt em hexadecimal."""
    if salt is None:
        salt = os.urandom(16)
    derivado = hashlib.pbkdf2_hmac(
        "sha256",
        senha.encode("utf-8"),
        salt,
        ITERACOES_PBKDF2,
    )
    return salt.hex(), derivado.hex()


def criar_banco_em_memoria() -> sqlite3.Connection:
    """Cria banco SQLite em memória já com senhas protegidas por hash e salt."""
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()
    cursor.execute(
        """
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY,
            usuario TEXT UNIQUE NOT NULL,
            salt_hex TEXT NOT NULL,
            hash_senha_hex TEXT NOT NULL,
            perfil TEXT NOT NULL
        )
        """
    )

    contas_lab = [
        ("alice", "SenhaForte@Lab2026", "padrao"),
        ("admin_lab", "Admin@Lab2026!", "administrador"),
    ]
    for usuario, senha, perfil in contas_lab:
        salt_hex, hash_hex = gerar_hash_senha(senha)
        cursor.execute(
            "INSERT INTO usuarios (usuario, salt_hex, hash_senha_hex, perfil) VALUES (?, ?, ?, ?)",
            (usuario, salt_hex, hash_hex, perfil),
        )

    conexao.commit()
    return conexao


def autenticar_seguro(conexao: sqlite3.Connection, usuario: str, senha: str) -> bool:
    """Autenticação segura usando consulta parametrizada e verificação constante."""
    if not usuario or not senha:
        return False

    cursor = conexao.cursor()
    registro = cursor.execute(
        "SELECT salt_hex, hash_senha_hex FROM usuarios WHERE usuario = ?",
        (usuario,),
    ).fetchone()

    if registro is None:
        return False

    salt_hex, hash_esperado_hex = registro
    _, hash_calculado_hex = gerar_hash_senha(senha, bytes.fromhex(salt_hex))
    return hmac.compare_digest(hash_calculado_hex, hash_esperado_hex)


def executar_autoteste() -> None:
    """Valida localmente que login válido funciona e entradas malformadas são rejeitadas."""
    conn = criar_banco_em_memoria()
    try:
        casos = [
            ("Login legítimo válido", "alice", "SenhaForte@Lab2026", True),
            ("Login legítimo com senha incorreta", "alice", "SenhaErrada", False),
            ("Metacaracteres SQL no campo usuário", "alice' --", "qualquer", False),
            ("Tentativa de bypass lógico no campo senha", "admin_lab", "' OR '1'='1", False),
            ("Campos vazios", "", "", False),
        ]

        print("=== Autoteste Defensivo — app_corrigido.py ===")
        todos_ok = True
        for descricao, usuario, senha, esperado in casos:
            obtido = autenticar_seguro(conn, usuario, senha)
            status = "PASS" if obtido == esperado else "FAIL"
            if status == "FAIL":
                todos_ok = False
            print(f"[{status}] {descricao}: obtido={obtido} | esperado={esperado}")

        if not todos_ok:
            raise SystemExit(1)
        print("\n[OK] Todas as validações de segurança passaram!")
    finally:
        conn.close()


if __name__ == "__main__":
    executar_autoteste()
