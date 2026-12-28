from app import create_app, db
from app.models import Meal, Asana

app = create_app()

with app.app_context():
    if Meal.query.count() == 0:
        sample_meals = [
            Meal(day_number=1, meal_type='breakfast', title='Овсяная каша на кокосовом молоке с ягодами и семенами чиа', calories=380, protein=11, fats=14, carbs=52, site_url='https://yogafuture.ru/nutrition'),
            Meal(day_number=1, meal_type='lunch', title='Крем-суп из красной чечевицы со специями и гренками', calories=490, protein=22, fats=12, carbs=72, site_url='https://yogafuture.ru/nutrition'),
            Meal(day_number=1, meal_type='dinner', title='Запеченные овощи с тофу и кунжутным соусом', calories=350, protein=19, fats=16, carbs=31, site_url='https://yogafuture.ru/nutrition'),
            Meal(day_number=4, meal_type='breakfast', title='Зеленый смузи-боул со шпинатом, бананом и гранолой', calories=410, protein=10, fats=13, carbs=63, site_url='https://yogafuture.ru/nutrition'),
            Meal(day_number=5, meal_type='lunch', title='Киноа с нутом, авокадо и свежими травами', calories=540, protein=20, fats=21, carbs=66, site_url='https://yogafuture.ru/nutrition'),
        ]
        db.session.add_all(sample_meals)

    if Asana.query.count() == 0:
        sample_asanas = [
            Asana(title='Собака мордой вниз', sanskrit_name='Адхо Мукха Шванасана', difficulty='beginner', target_goal='balance', contraindications='wrist_pain, high_pressure', duration_minutes=5, site_url='https://yogafuture.ru/asanas'),
            Asana(title='Поза воина II', sanskrit_name='Вирабхадрасана II', difficulty='beginner', target_goal='weight_loss', contraindications='knees', duration_minutes=7, site_url='https://yogafuture.ru/asanas'),
            Asana(title='Поза ребенка', sanskrit_name='Баласана', difficulty='beginner', target_goal='stress_relief', contraindications='knees, pregnancy', duration_minutes=5, site_url='https://yogafuture.ru/asanas'),
            Asana(title='Поза кошки-коровы', sanskrit_name='Марджариасана', difficulty='beginner', target_goal='back_pain', contraindications='', duration_minutes=5, site_url='https://yogafuture.ru/asanas'),
            Asana(title='Поза лодки', sanskrit_name='Навасана', difficulty='intermediate', target_goal='weight_loss', contraindications='back_pain, pregnancy', duration_minutes=6, site_url='https://yogafuture.ru/asanas'),
        ]
        db.session.add_all(sample_asanas)

    db.session.commit()
    print("Тестовые блюда и асаны успешно добавлены в базу!")
