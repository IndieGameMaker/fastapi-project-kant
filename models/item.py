"""
Pydantic
- 데이터 구조화 (클래스)
- 데이터 타입 유효성 검증
- JSON 자동 변환
"""
# HTTPException HTTP 오류 응답 발생시키는 FastAPI 클래스
from fastapi import FastAPI, HTTPException
# Pydantic의 데이터 검증 기능을 제공하는 기본 클래스
from pydantic import BaseModel, Field
# 열거형(Enumerator) Enum 파이썬 표준 라이브러리
from enum import Enum

# itemColor : ItemColor
# red/green/blue
class ItmeColor(str, Enum):
    red = "red"
    green = "green"
    blue = "blue"

class Item(BaseModel):
    id: int
    name: str = Field(description="상품명")
    color: ItmeColor | None = Field(default=None, description="상품 색상")
