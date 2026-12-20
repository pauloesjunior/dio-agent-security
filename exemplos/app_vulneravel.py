"""
app_vulneravel.py

ATENÇÃO: este código contém uma vulnerabilidade de SQL Injection DE PROPÓSITO.
É um exemplo didático para a skill "vulnerability-analysis" do DIO Agent.
NUNCA use este padrão em um sistema real.

Como testar:
    pip install flask
    python app_vulneravel.py
    # depois peça ao DIO Agent para analisar este arquivo como especialista em AppSec
"""

import sqlite3

from flask import Flask, request

app = Flask(__name__)
DB_PATH = "usuarios_teste.db"


def preparar_banco_de_teste():
    """Cria um banco SQLite de teste com um usuário fictício."""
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

    # ⚠️ VULNERÁVEL: a entrada do usuário é concatenada diretamente na query.
    # Um atacante pode enviar, por exemplo, usuario = admin' -- para ignorar
    # a checagem de senha.
    consulta = (
        f"SELECT * FROM usuarios WHERE usuario = '{usuario}' "
        f"AND senha = '{senha}'"
    )
    cursor.execute(consulta)
    resultado = cursor.fetchone()
    conexao.close()

    if resultado:
        return "Login bem-sucedido!"
    return "Usuário ou senha inválidos."


if __name__ == "__main__":
    preparar_banco_de_teste()
    app.run(debug=True)
