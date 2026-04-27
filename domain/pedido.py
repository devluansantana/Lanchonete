
from typing import List
from domain.cliente import Cliente
from domain.produto import Produto

class Pedido:
    _contador = 1

    def __init__(self, cliente: Cliente, qtd_max_produtos: int):
        self.codigo = Pedido._contador
        Pedido._contador += 1

        self.cliente = cliente
        self.produtos: List[Produto] = []
        self.qtd_max_produtos = qtd_max_produtos
        self.estaEntregue = False
        self._total = 0.0

    def adicionar_produto(self, produto: Produto) -> bool:
        if len(self.produtos) >= self.qtd_max_produtos:
            return False
        self.produtos.append(produto)
        return True

    def finalizar(self):
        self.estaEntregue = True
        self._total = sum(p.preco_final() for p in self.produtos)

    def obter_total(self) -> float:
        if not self.estaEntregue:
            return 0
        return self._total
