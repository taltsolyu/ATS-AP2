from flask import Flask, jsonify, render_template, request

from database import get_connection, init_db
from payment import GatewayPagamento
from services import listar_produtos, processar_compra


def create_app(gateway_pagamento=None):
    app = Flask(__name__)
    gateway = gateway_pagamento or GatewayPagamento()

    @app.route("/")
    def index():
        return render_template("index.html")

    @app.route("/produtos", methods=["GET"])
    def produtos():
        conn = get_connection()
        try:
            return jsonify({"produtos": listar_produtos(conn)}), 200
        finally:
            conn.close()

    @app.route("/comprar", methods=["POST"])
    def comprar():
        payload = request.get_json(silent=True) or request.form
        try:
            produto_id = int(payload.get("produto_id"))
            quantidade = int(payload.get("quantidade", 1))
        except (TypeError, ValueError):
            return jsonify({"erro": "Dados inválidos"}), 400

        conn = get_connection()
        try:
            resultado = processar_compra(conn, gateway, produto_id, quantidade)
            return jsonify(resultado), 200
        except ValueError as exc:
            return jsonify({"erro": str(exc)}), 400
        finally:
            conn.close()

    return app


app = create_app()

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)
