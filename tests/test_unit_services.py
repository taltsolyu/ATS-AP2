import pytest
from unittest.mock import Mock

from services import buscar_produto, listar_produtos, processar_compra, atualizar_estoque


def test_listar_produtos_retorna_lista(test_db):
    produtos = listar_produtos(test_db)
    assert len(produtos) >= 3
    assert {"id", "nome", "preco", "estoque"}.issubset(produtos[0].keys())


def test_buscar_produto_existente(test_db):
    produto = buscar_produto(test_db, 1)
    assert produto["nome"] == "Teclado Mecânico"
    assert produto["estoque"] == 10


def test_buscar_produto_inexistente(test_db):
    assert buscar_produto(test_db, 999) is None


def test_atualizar_estoque(test_db):
    atualizar_estoque(test_db, 1, 7)
    produto = buscar_produto(test_db, 1)
    assert produto["estoque"] == 7


def test_atualizar_estoque_negativo_falha(test_db):
    with pytest.raises(ValueError, match="Estoque não pode ser negativo"):
        atualizar_estoque(test_db, 1, -1)


def test_processar_compra_com_sucesso(test_db):
    gateway = Mock()
    gateway.cobrar.return_value = True

    resultado = processar_compra(test_db, gateway, produto_id=1, quantidade=2)

    assert resultado["status"] == "sucesso"
    assert resultado["valor_total"] == 500.0
    gateway.cobrar.assert_called_once_with(500.0)
    assert buscar_produto(test_db, 1)["estoque"] == 8


def test_processar_compra_quantidade_invalida(test_db):
    gateway = Mock()
    with pytest.raises(ValueError, match="Quantidade deve ser maior que zero"):
        processar_compra(test_db, gateway, produto_id=1, quantidade=0)
    gateway.cobrar.assert_not_called()


def test_processar_compra_produto_inexistente(test_db):
    gateway = Mock()
    with pytest.raises(ValueError, match="Produto não encontrado"):
        processar_compra(test_db, gateway, produto_id=999, quantidade=1)
    gateway.cobrar.assert_not_called()


def test_processar_compra_sem_estoque(test_db):
    gateway = Mock()
    with pytest.raises(ValueError, match="Estoque insuficiente"):
        processar_compra(test_db, gateway, produto_id=3, quantidade=1)
    gateway.cobrar.assert_not_called()
