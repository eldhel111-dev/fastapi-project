from fastapi import APIRouter, HTTPException
from models.item import Item, ItemColor, prod_items

router = APIRouter(prefix="/items", tags=["상품"])

# =====================================
# 경로 데코레이터
# http://localhost:8000/items/{item_id}
# http://127.0.0.1:8000/items/123
# 쿼리 매개 변수 q: query
# http://127.0.0.1:8000/items/123?q=abc&price=20000
# =====================================
@router.get("/{item_id}", summary="개별 상품 조회")
def read_item(item_id : int) -> Item:
    if item_id not in prod_items:
        raise HTTPException(status_code=404, detail="없는 아이템입니다")
    
    return prod_items[item_id]

# 상품 id, 가격, 수량을 입력 받아서 합계금액을 반환 라우터
# http://127.0.0.1:8000/items/1234?q=abc&price=1000&qty=5
@router.get("/order/{item_id}")
def sum_price(item_id : int, price:int = 1000, qty: int = 1):
    return{"sum_price": price * qty}