
from pydantic import BaseModel

class PedidoCreate(BaseModel):
    cpf: str
    cod_produto: int
    qtd_max_produtos: int

class PedidoAddItem(BaseModel):
    cod_produto: int

class PedidoOut(BaseModel):
    codigo: int
    cpf: str
    estaEntregue: bool
    produtos: list[int]
