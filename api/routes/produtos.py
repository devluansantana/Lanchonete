from fastapi import APIRouter, HTTPException
from schemas.produto import ProdutoCreate, ProdutoOut, ProdutoAlterarValor
from services.lanchonete_service import service

router = APIRouter(prefix="/produtos", tags=["produtos"])


@router.post("", response_model=ProdutoOut)
def criar(payload: ProdutoCreate):
    produto = service.criar_produto(
        payload.id,
        payload.valor,
        payload.tipo,
        payload.desconto_percentual
    )
    return ProdutoOut(**produto.__dict__)


@router.get("/{id}", response_model=ProdutoOut)
def obter(id: int):
    produto = service.obter_produto(id)
    if not produto:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    return ProdutoOut(**produto.__dict__)


@router.put("/{id}/valor")
def alterar_valor(id: int, payload: ProdutoAlterarValor):
    alterou = service.alterar_valor_produto(id, payload.novo_valor)
    if not alterou:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    return {"alterou": True}
