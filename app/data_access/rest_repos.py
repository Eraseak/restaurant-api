from sqlalchemy.orm import Session, joinedload
from app.db.models import Restaurant 

class RestaurantRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, restaurant_id: int):
        return (
            self.db.query(Restaurant)
            .options(joinedload(Restaurant.menu_items))
            .filter(Restaurant.id == restaurant_id)
            .first()
        )
    
    def create(self, name: str, cuisine_type: str, city: str):
        restaurant = Restaurant(
            name=name,
            cuisine_type=cuisine_type,
            city=city
        )
        self.db.add(restaurant)
        self.db.commit()
        self.db.refresh(restaurant)
        return restaurant
    