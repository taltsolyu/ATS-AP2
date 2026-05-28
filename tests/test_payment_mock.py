from unittest.mock import Mock, call

from services import processar_compra, buscar_produto


def test_gateway_e_chamado_antes_da_baixa_de_estoque(test_db):
    eventos = []
    gateway = Mock()

    def cobrar(valor):
        eventos.append(("cobrar", valor))
        estoque_durante_cobranca = buscar_produto(test_db, 1)["estoque"]
        eventos.append(("estoque_durante_cobranca", estoque_durante_cobranca))
        return True

    gateway.cobrar.side_effect = cobrar

    processar_compra(test_db, gateway, produto_id=1, quantidade=1)

    assert eventos == [("cobrar", 250.0), ("estoque_durante_cobranca", 10)]
    assert buscar_produto(test_db, 1)["estoque"] == 9
    assert gateway.method_calls == [call.cobrar(250.0)]
