# language: pt
Funcionalidade: Compra com sucesso

  Cenário: Cliente compra um produto disponível em estoque
    Dado que existe um produto "Teclado Mecânico" com estoque 10 e preço 250
    Quando o cliente compra 2 unidades desse produto
    Então a compra deve ser aprovada
    E o estoque final do produto deve ser 8
