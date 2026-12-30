from fastapi import APIRouter
from models.item import Item

router = APIRouter(prefix="/items", tags=["상품"])

# =====================================
# 경로 데코레이터
# http://127.0.0.1:8000/items/123
# 쿼리 매개 변수 q: query
# http://127.0.0.1:8000/items/123?q=abc&price=20000
# =====================================
@router.get("/{item_id}")
def read_item(item_id : int) -> Item:
    # DB에서 해당 item_id 쿼리 리턴되는 상품명을 반환
    return Item(id=item_id, name="기계식 키보드")

# 상품 id, 가격, 수량을 입력 받아서 합계금액을 반환 라우터
# http://127.0.0.1:8000/items/1234?q=abc&price=1000&qty=5
@router.get("/order/.{item_id}")
def sum_price(item_id : int, price:int = 1000, qty: int = 1):
    return{"sum_price": price * qty}
