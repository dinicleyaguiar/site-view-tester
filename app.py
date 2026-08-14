from flask import Flask, jsonify, render_template_string
import sqlite3
from pathlib import Path
from datetime import datetime

app = Flask(__name__)

DB = Path(__file__).with_name("views.db")


def db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS pageviews (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            created_at TEXT NOT NULL,
            user_agent TEXT
        )
    """)
    conn.commit()
    conn.close()


HTML = """
<!doctype html>
<html lang="pt-BR">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Pageview Lab</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 760px;
            margin: 60px auto;
            padding: 0 20px;
            background: #f5f5f5;
        }
        .card {
            background: white;
            padding: 32px;
            border-radius: 18px;
            box-shadow: 0 8px 30px rgba(0,0,0,.08);
        }
        .number {
            font-size: 64px;
            font-weight: 700;
            margin: 18px 0;
        }
        .muted {
            color: #666;
        }
        button {
            border: 0;
            padding: 12px 18px;
            border-radius: 10px;
            cursor: pointer;
        }
    </style>
</head>
<body>
<div class="card">
    <h1>Pageview Lab</h1>
    <p>Visualizações registradas:</p>
    <div class="number" id="views">...</div>
    <p class="muted">
        Cada carregamento desta página envia um pageview para o contador local.
    </p>
    <button onclick="location.reload()">Recarregar</button>
</div>

<script>
async function registrarVisualizacao() {
    await fetch("/api/pageview", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        }
    });

    const resposta = await fetch("/api/stats");
    const dados = await resposta.json();

    document.querySelector("#views").textContent = dados.views;
}

registrarVisualizacao();
</script>
</body>
</html>
"""


@app.get("/")
def home():
    return render_template_string(HTML)


@app.post("/api/pageview")
def pageview():
    from flask import request

    conn = db()

    conn.execute(
        "INSERT INTO pageviews (created_at, user_agent) VALUES (?, ?)",
        (
            datetime.now().isoformat(timespec="seconds"),
            request.headers.get("User-Agent", ""),
        ),
    )

    conn.commit()

    total = conn.execute(
        "SELECT COUNT(*) AS total FROM pageviews"
    ).fetchone()["total"]

    conn.close()

    return jsonify({
        "ok": True,
        "views": total
    })


@app.get("/api/stats")
def stats():
    conn = db()

    total = conn.execute(
        "SELECT COUNT(*) AS total FROM pageviews"
    ).fetchone()["total"]

    conn.close()

    return jsonify({
        "views": total
    })


@app.post("/api/reset")
def reset():
    conn = db()
    conn.execute("DELETE FROM pageviews")
    conn.commit()
    conn.close()

    return jsonify({
        "ok": True,
        "views": 0
    })


if __name__ == "__main__":
    init_db()

    print()
    print("Pageview Lab")
    print("Abra: http://127.0.0.1:5000")
    print()

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
