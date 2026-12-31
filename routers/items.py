from fastapi import APIRouter, HTTPException
from models.item import Item, ItemColor, prod_items

router = APIRouter(prefix="/items", tags=["상품"])

# =========================================
# 경로 데코레이터
# http://127.0.0.1:8000/items/123
# 쿼리 매개변수 q : query
# http://127.0.0.1:8000/items/123?q=abc&price=20000
# =========================================
@router.get("/{item_id}", summary="개별 상품 조회")
def read_item(item_id : int) -> Item:
    if item_id not in prod_items:
        raise HTTPException(status_code=404, detail="없는 아이템입니다.")

    return prod_items[item_id]

# 퀴즈 - 1
# 상품Id, 가격, 수량를 입력받아서 합계금액을 반환 라우터(GET 메서드)
# http://localhost:8000/items/order/1234?price=1000&qty=5
@router.get("/order/{item_id}")
def sum_price(item_id: int, price: int = 1000, qty: int = 1):
    return {"sum_price": price * qty}

# =========================================
# 상품 등록 (POST)
# =========================================
# prefix="/items"
# http://localhost:8000/items
@router.post("", summary="상품 등록", status_code=201)
def create_item(item: Item) -> Item:
    if item.id in prod_items:
        raise HTTPException(status_code=400, detail="이미 등록된 상품입니다.")

    # 딕셔너리[키] = 값  (수정, 추가) - Subscription 문법
    prod_items[item.id] = item
    return item

    