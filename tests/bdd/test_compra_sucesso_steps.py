import pytest
from unittest.mock import Mock

from pytest_bdd import given, parsers, scenarios, then, when

from services import buscar_produto, processar_compra

scenarios("compra_sucesso.feature")


@pytest.fixture
def contexto_bdd():
    return {}


@given(parsers.parse('que existe um produto "{nome}" com estoque {estoque:d} e preço {preco:d}'))
def produto_existente(test_db, nome, estoque, preco):
    test_db.execute("DELETE FROM produtos")
    test_db.execute(
        "INSERT INTO produtos (id, nome, preco, estoque) VALUES (?, ?, ?, ?)",
        (1, nome, preco, estoque),
    )
    test_db.commit()


@when(parsers.parse("o cliente compra {quantidade:d} unidades desse produto"))
def cliente_compra(test_db, contexto_bdd, quantidade):
    gateway = Mock()
    gateway.cobrar.return_value = True
    contexto_bdd["resultado_compra"] = processar_compra(
        test_db, gateway, produto_id=1, quantidade=quantidade
    )


@then("a compra deve ser aprovada")
def compra_aprovada(contexto_bdd):
    assert contexto_bdd["resultado_compra"]["status"] == "sucesso"


@then(parsers.parse("o estoque final do produto deve ser {estoque_final:d}"))
def estoque_final(test_db, estoque_final):
    produto = buscar_produto(test_db, 1)
    assert produto["estoque"] == estoque_final
