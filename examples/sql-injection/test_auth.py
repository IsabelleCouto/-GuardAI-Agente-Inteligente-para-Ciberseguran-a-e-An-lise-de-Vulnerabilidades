"""Teste local de regressão para o exemplo de SQL Injection.

Roda os mesmos casos contra a versão vulnerável e a versão segura.
Tudo acontece em memória (SQLite), sem rede e sem arquivos.

Uso: python examples/sql-injection/test_auth.py
Resultado esperado: a versão vulnerável FALHA no caso de injeção
e a versão segura PASSA em todos os casos.
"""
import importlib.util
import sys
from pathlib import Path

AQUI = Path(__file__).parent


def carregar(nome_arquivo):
    spec = importlib.util.spec_from_file_location(nome_arquivo, AQUI / f"{nome_arquivo}.py")
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


CASOS = [
    ("login legítimo é aceito", "aluno", "senha123", True),
    ("senha errada é recusada", "aluno", "errada", False),
    ("entrada com sintaxe SQL é tratada como texto comum", "aluno' --", "qualquer", False),
]


def executar(nome_arquivo):
    app = carregar(nome_arquivo)
    falhas = 0
    print(f"\n== {nome_arquivo}.py ==")
    for descricao, usuario, senha, esperado in CASOS:
        db = app.create_database()
        try:
            obtido = bool(app.authenticate(db, usuario, senha))
        except Exception as erro:  # sintaxe SQL quebrada também é sinal de problema
            obtido = f"erro: {type(erro).__name__}"
        ok = obtido == esperado
        falhas += 0 if ok else 1
        print(f"[{'PASSA' if ok else 'FALHA'}] {descricao}")
    return falhas


if __name__ == "__main__":
    falhas_vulneravel = executar("app_vulnerable")
    falhas_segura = executar("app_secure")
    print(f"\nFalhas na versão vulnerável: {falhas_vulneravel} (esperado: >= 1)")
    print(f"Falhas na versão segura:     {falhas_segura} (esperado: 0)")
    sys.exit(0 if falhas_vulneravel >= 1 and falhas_segura == 0 else 1)
