from pydantic import BaseModel
from typing import List

class MenuItemResponse(BaseModel):
    id: int
    dish_name: str
    price: float

    class Config:
        from_attributes = True 

class RestaurantCreate(BaseModel):
    name: str
    cuisine_type: str
    city: str

class RestaurantResponse(BaseModel):
    id: int
    name: str
    cuisine_type: str
    city: str
    menu_items: List[MenuItemResponse] = []

    class Config:
        from_attributes = True
    