from app.db.session import SessionLocal
from app.db.models import Restaurant, MenuItem


def seed_data():
    db = SessionLocal()

    try:
        existing_restaurant = db.query(Restaurant).first()
        if existing_restaurant:
            print("Тестовые данные уже есть")
            return

        restaurant1 = Restaurant(
            name="Dostar",
            cuisine_type="Kazakh",
            city="Karaganda"
        )

        restaurant2 = Restaurant(
            name="Italia",
            cuisine_type="Italian",
            city="Astana"
        )

        db.add_all([restaurant1, restaurant2])
        db.commit()

        db.refresh(restaurant1)
        db.refresh(restaurant2)

        menu_items = [
            MenuItem(
                dish_name="Beshbarmak",
                price=3500,
                restaurant_id=restaurant1.id
            ),
            MenuItem(
                dish_name="Kazy",
                price=4200,
                restaurant_id=restaurant1.id
            ),
            MenuItem(
                dish_name="Pizza",
                price=3000,
                restaurant_id=restaurant2.id
            ),
            MenuItem(
                dish_name="Pasta",
                price=2800,
                restaurant_id=restaurant2.id
            ),
        ]

        db.add_all(menu_items)
        db.commit()

        print("Тестовые данные успешно добавлены")

    finally:
        db.close()


if __name__ == "__main__":
    seed_data()