from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.rest_schema import RestaurantCreate, RestaurantResponse
from app.data_access.rest_repos import RestaurantRepository
from app.business_logic.rest_service import RestaurantService

router = APIRouter(prefix="/restaurant", tags=["Restaurants"])

@router.get("/{restaurant_id}", response_model=RestaurantResponse)
def get_restaurant_id(restaurant_id: int, db: Session = Depends(get_db)):
    repository = RestaurantRepository(db)
    service = RestaurantService(repository)

    restaurant = service.get_restaurant_by_id(restaurant_id)
    if not restaurant:
        raise HTTPException(status_code=404, detail="Restaurant not found")
    
    return restaurant

@router.post("/", response_model=RestaurantResponse, status_code=201)
def create_restaurant(data: RestaurantCreate, db: Session = Depends(get_db)):
    repository = RestaurantRepository(db)
    service = RestaurantService(repository)

    return service.create_restaurant(data)
