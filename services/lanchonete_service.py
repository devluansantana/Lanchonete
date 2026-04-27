from domain.cliente import Cliente
from domain.produto import Produto
from repositories.memory import db

class LanchoneteService:
    def criar_cliente(self, cpf: str, nome: str = "") -> Cliente:
        #regra simples: se já existe, retorna o mesmo
        if cpf in db.clientes_por_cpf:
            return db.clientes_por_cpf[cpf]
        cliente = Cliente(cpf=cpf, nome=nome)
        db.clientes_por_cpf[cpf] = cliente
        return cliente

    def obter_cliente(self, cpf: str) -> Cliente | None:
        return db.clientes_por_cpf.get(cpf)

    def criar_produto(self, id: int, valor: float, tipo: int, desconto_percentual: float = 0.0) -> Produto:
        produto = Produto(id=id, valor=valor, tipo=tipo, desconto_percentual=desconto_percentual)
        db.produtos_por_id[id] = produto
        return produto

    def obter_produto(self, id: int) -> Produto | None:
        return db.produtos_por_id.get(id)

    def alterar_valor_produto(self, id: int, novo_valor: float) -> bool:
        produto = self.obter_produto(id)
        if not produto:
            return False
        produto.valor = novo_valor
        return True


from domain.pedido import Pedido

    def criar_pedido(self, cpf: str, cod_produto: int, qtd_max_produtos: int):
        cliente = self.obter_cliente(cpf)
        if not cliente:
            return None

        produto = self.obter_produto(cod_produto)
        if not produto:
            return None

        pedido = Pedido(cliente, qtd_max_produtos)
        pedido.adicionar_produto(produto)

        db.pedidos_por_codigo[pedido.codigo] = pedido
        return pedido

    def adicionar_item_pedido(self, cod_pedido: int, cod_produto: int):
        pedido = db.pedidos_por_codigo.get(cod_pedido)
        if not pedido:
            return None

        produto = self.obter_produto(cod_produto)
        if not produto:
            return None

        return pedido.adicionar_produto(produto)

    def finalizar_pedido(self, cod_pedido: int):
        pedido = db.pedidos_por_codigo.get(cod_pedido)
        if not pedido:
            return None

        pedido.finalizar()
        return pedido.obter_total()

    def obter_pedido(self, cod_pedido: int):
        return db.pedidos_por_codigo.get(cod_pedido)

service = LanchoneteService()