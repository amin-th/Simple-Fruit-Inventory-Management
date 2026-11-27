
from typing import List, Optional

from fastapi import APIRouter, Depends, Query, status

from service.fruit_service import FruitService
from utils.schema import FruitCreate, FruitUpdate, FruitResponse, InventorySummary, StockAdjust

router = APIRouter(prefix="/fruits", tags=["Fruit"])



@router.get("", response_model=List[FruitResponse])
def get_all_fruits(
    search: Optional[str] = None,
):
    return FruitService().get_fruits(search)


@router.get("/summary", response_model=InventorySummary)
def get_summary():
    return FruitService().get_summary()

@router.post("", response_model=FruitResponse, status_code=status.HTTP_201_CREATED)
def add_fruit(payload: FruitCreate):
    return FruitService().add_fruit(payload)


@router.patch("/{sku}", response_model=FruitResponse)
def update_fruit(sku: str, payload: FruitUpdate):
    return FruitService().update_fruit(sku, payload)


@router.delete("/{sku}", status_code=status.HTTP_204_NO_CONTENT)
def delete_fruit(sku: str):
    FruitService().delete_fruit(sku)


