"""
app_corrigido.py

Versão corrigida de app_vulneravel.py — mesma funcionalidade, sem a
vulnerabilidade de SQL Injection. A correção usa consulta parametrizada
(prepared statement): a entrada do usuário nunca é concatenada na query,
é passada como parâmetro separado, que o driver do banco trata como DADO,
nunca como parte do COMANDO SQL.
"""

import sqlite3

from flask import Flask, request

app = Flask(__name__)
DB_PATH = "usuarios_teste.db"


def preparar_banco_de_teste():
    conexao = sqlite3.connect(DB_PATH)
    conexao.execute(
        "CREATE TABLE IF NOT EXISTS usuarios (usuario TEXT, senha TEXT)"
    )
    conexao.execute(
        "INSERT INTO usuarios (usuario, senha) VALUES ('admin', 'senha123')"
    )
    conexao.commit()
    conexao.close()


@app.route("/login", methods=["POST"])
def login():
    usuario = request.form.get("usuario", "")
    senha = request.form.get("senha", "")

    conexao = sqlite3.connect(DB_PATH)
    cursor = conexao.cursor()

    # ✅ CORRIGIDO: consulta parametrizada. Os valores de 'usuario' e 'senha'
    # são passados como parâmetros (?, ?), nunca concatenados na string SQL.
    # Mesmo que o atacante envie usuario = admin' -- , o banco trata esse
    # texto inteiro como um valor literal a ser comparado, não como código SQL.
    consulta = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    cursor.execute(consulta, (usuario, senha))
    resultado = cursor.fetchone()
    conexao.close()

    if resultado:
        return "Login bem-sucedido!"
    return "Usuário ou senha inválidos."


if __name__ == "__main__":
    preparar_banco_de_teste()
    app.run(debug=True)
