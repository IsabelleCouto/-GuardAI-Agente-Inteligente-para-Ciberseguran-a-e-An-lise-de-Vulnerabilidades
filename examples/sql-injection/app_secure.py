"""Exemplo didático local: consulta SQL parametrizada.

Execute somente em ambiente local. O banco SQLite existe apenas em memória.
"""
import sqlite3


def create_database():
    connection = sqlite3.connect(":memory:")
    connection.execute(
        "CREATE TABLE users (username TEXT NOT NULL, password TEXT NOT NULL)"
    )
    connection.execute(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        ("aluno", "senha123"),
    )
    return connection


def authenticate(connection, username, password):
    # SEGURO: valores são enviados como parâmetros, não concatenados ao SQL.
    query = (
        "SELECT username FROM users "
        "WHERE username = ? AND password = ?"
    )
    return connection.execute(query, (username, password)).fetchone()


if __name__ == "__main__":
    db = create_database()
    user = input("Usuário: ")
    secret = input("Senha: ")
    print("Autenticado." if authenticate(db, user, secret) else "Credenciais inválidas.")
