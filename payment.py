class GatewayPagamento:
    def cobrar(self, valor: float) -> bool:
        """Simula uma cobrança real.

        Em testes, esta classe deve ser substituída por Mock.
        """
        if valor <= 0:
            raise ValueError("Valor inválido para cobrança")
        return True
