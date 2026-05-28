from database import get_connection
from services import buscar_produto


def test_database_url_aponta_para_banco_de_teste(test_db):
    conn = get_connection()
    try:
        produto = buscar_produto(conn, 1)
        assert produto["nome"] == "Teclado Mecânico"
    finally:
        conn.close()
