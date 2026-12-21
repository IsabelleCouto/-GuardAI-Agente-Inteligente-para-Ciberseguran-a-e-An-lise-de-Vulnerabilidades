"""Exemplo didático local: consulta vulnerável a SQL Injection.

Execute somente em ambiente local. O banco SQLite existe apenas em memória.
"""
import sqlite3


def create_database():
    connection = sqlite3.connect(":memory:")
    connection.execute(
        "CREATE TABLE users (username TEXT NOT NULL, password TEXT NOT NULL)"
    )
    connection.execute(
        "INSERT INTO users (username, password) VALUES ('aluno', 'senha123')"
    )
    return connection


def authenticate(connection, username, password):
    # ERRO: dados controlados pelo usuário são concatenados ao comando SQL.
    query = (
        "SELECT username FROM users "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    return connection.execute(query).fetchone()


if __name__ == "__main__":
    db = create_database()
    user = input("Usuário: ")
    secret = input("Senha: ")
    print("Autenticado." if authenticate(db, user, secret) else "Credenciais inválidas.")
