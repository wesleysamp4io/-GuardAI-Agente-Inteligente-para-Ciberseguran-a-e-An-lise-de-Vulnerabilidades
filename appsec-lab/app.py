"""Versão corrigida do laboratório GuardAI: SQL parametrizado."""
import sqlite3
from pathlib import Path
from flask import Flask, render_template_string, request

DB = Path(__file__).resolve().parent / "appsec-lab.db"
FORM = """<!doctype html><html lang="pt-br"><meta charset="utf-8">
<title>GuardAI Lab - corrigido</title><h1>Login (versão corrigida)</h1>
<form method="post" action="/login">
<label>Usuário <input name="username"></label><br>
<label>Senha <input name="password" type="password"></label><br>
<button>Entrar</button></form>"""


def create_app(database=DB):
    database = Path(database)
    database.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(database) as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT UNIQUE, password TEXT)")
        conn.execute("INSERT OR IGNORE INTO users(username,password) VALUES (?,?)", ("aluno", "dio123"))
    app = Flask(__name__)

    @app.get("/")
    def index():
        return render_template_string(FORM)

    @app.post("/login")
    def login():
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        # CORRIGIDO: dados separados da estrutura SQL.
        query = "SELECT username FROM users WHERE username = ? AND password = ?"
        with sqlite3.connect(database) as conn:
            result = conn.execute(query, (username, password)).fetchone()
        return ("Login realizado (corrigido).", 200) if result else ("Credenciais inválidas.", 401)

    return app


if __name__ == "__main__":
    print("Laboratório local: http://127.0.0.1:5000 | aluno / dio123")
    create_app().run(host="127.0.0.1", port=5000, debug=False)
