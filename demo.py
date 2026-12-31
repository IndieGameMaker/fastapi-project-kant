# model_dump 메서드
# 부분 Update 처리할 때 많이 활용
from pydantic import BaseModel

class Product(BaseModel):
    name: str
    price: int
    stock: int = 0

product = Product(name="keyboard", price=50000)

# 클래스 객체를 파이썬 딕셔너리로 변화 {"키":"값"}
data = product.model_dump(exclude_unset=True)
print(data)

