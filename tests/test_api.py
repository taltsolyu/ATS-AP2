
def test_get_produtos_retorna_200(client):
    response = client.get("/produtos")

    assert response.status_code == 200
    data = response.get_json()
    assert "produtos" in data
    assert {"id", "nome", "preco", "estoque"}.issubset(data["produtos"][0].keys())


def test_post_comprar_sucesso(client):
    response = client.post("/comprar", json={"produto_id": 1, "quantidade": 1})

    assert response.status_code == 200
    assert response.get_json()["mensagem"] == "Compra realizada com sucesso"


def test_post_comprar_dados_invalidos(client):
    response = client.post("/comprar", json={"produto_id": "abc", "quantidade": 1})

    assert response.status_code == 400
    assert response.get_json()["erro"] == "Dados inválidos"


def test_post_comprar_sem_estoque(client):
    response = client.post("/comprar", json={"produto_id": 3, "quantidade": 1})

    assert response.status_code == 400
    assert response.get_json()["erro"] == "Estoque insuficiente"
