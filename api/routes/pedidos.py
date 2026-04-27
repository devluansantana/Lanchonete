
from fastapi import APIRouter, HTTPException
from schemas.pedido import PedidoCreate, PedidoAddItem, PedidoOut
from services.lanchonete_service import service

router = APIRouter(prefix="/lanchonete/pedidos", tags=["Pedidos"])

@router.post("", response_model=PedidoOut)
def criar_pedido(payload: PedidoCreate):
    pedido = service.criar_pedido(payload.cpf, payload.cod_produto, payload.qtd_max_produtos)
    if not pedido:
        raise HTTPException(status_code=404, detail="Cliente ou produto não encontrado")

    return PedidoOut(
        codigo=pedido.codigo,
        cpf=pedido.cliente.cpf,
        estaEntregue=pedido.estaEntregue,
        produtos=[p.id for p in pedido.produtos]
    )

@router.put("/{cod_pedido}/itens")
def adicionar_item(cod_pedido: int, payload: PedidoAddItem):
    ok = service.adicionar_item_pedido(cod_pedido, payload.cod_produto)
    if ok is None:
        raise HTTPException(status_code=404, detail="Pedido ou produto não encontrado")
    if ok is False:
        raise HTTPException(status_code=400, detail="Limite de produtos excedido")

    return {"adicionado": True}

@router.post("/{cod_pedido}/finalizar")
def finalizar_pedido(cod_pedido: int):
    total = service.finalizar_pedido(cod_pedido)
    if total is None:
        raise HTTPException(status_code=404, detail="Pedido não encontrado")

    return {"total": total}

@router.get("/{cod_pedido}", response_model=PedidoOut)
def obter_pedido(cod_pedido: int):
    pedido = service.obter_pedido(cod_pedido)
    if not pedido:
        raise HTTPException(status_code=404, detail="Pedido não encontrado")

    return PedidoOut(
        codigo=pedido.codigo,
        cpf=pedido.cliente.cpf,
        estaEntregue=pedido.estaEntregue,
        produtos=[p.id for p in pedido.produtos]
    )
