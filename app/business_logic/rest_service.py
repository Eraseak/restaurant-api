from app.data_access.rest_repos import RestaurantRepository


class RestaurantService:
    def __init__(self, repository: RestaurantRepository):
        self.repository = repository

    def get_restaurant_by_id(self, restaurant_id: int):
        return self.repository.get_by_id(restaurant_id)

    def create_restaurant(self, data):
        return self.repository.create(
            name=data.name,
            cuisine_type=data.cuisine_type,
            city=data.city
        )