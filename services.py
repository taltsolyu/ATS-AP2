def row_to_dict(row):
    if row is None:
        return None
    return dict(row)


def listar_produtos(conn):
    rows = conn.execute(
        "SELECT id, nome, preco, estoque FROM produtos ORDER BY id"
    ).fetchall()
    return [row_to_dict(row) for row in rows]


def buscar_produto(conn, produto_id: int):
    row = conn.execute(
        "SELECT id, nome, preco, estoque FROM produtos WHERE id = ?",
        (produto_id,),
    ).fetchone()
    return row_to_dict(row)


def atualizar_estoque(conn, produto_id: int, novo_estoque: int):
    if novo_estoque < 0:
        raise ValueError("Estoque não pode ser negativo")

    conn.execute(
        "UPDATE produtos SET estoque = ? WHERE id = ?",
        (novo_estoque, produto_id),
    )
    conn.commit()


def processar_compra(conn, gateway_pagamento, produto_id: int, quantidade: int):
    if quantidade <= 0:
        raise ValueError("Quantidade deve ser maior que zero")

    produto = buscar_produto(conn, produto_id)
    if produto is None:
        raise ValueError("Produto não encontrado")

    if produto["estoque"] < quantidade:
        raise ValueError("Estoque insuficiente")

    valor_total = produto["preco"] * quantidade
    gateway_pagamento.cobrar(valor_total)

    atualizar_estoque(conn, produto_id, produto["estoque"] - quantidade)

    return {
        "status": "sucesso",
        "mensagem": "Compra realizada com sucesso",
        "produto": produto["nome"],
        "quantidade": quantidade,
        "valor_total": valor_total,
    }
