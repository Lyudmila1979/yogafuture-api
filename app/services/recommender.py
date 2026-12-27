from sqlalchemy import func
from app.models import Meal, Asana, User


def recommend_meals(remaining_calories: int, meal_type: str = None, limit: int = 3) -> list:
    """
    Подбирает блюда из 30-дневного меню под остаток калорий на день.
    """
    if remaining_calories <= 0:
        return []

    query = Meal.query
    if meal_type:
        query = query.filter_by(meal_type=meal_type)
        target_for_meal = remaining_calories
    else:
        # Если тип приема пищи не указан, ориентируемся примерно на треть остатка
        target_for_meal = remaining_calories // 3

    # Ищем блюда, которые не превышают остаток калорий + небольшой запас (50 ккал),
    # и сортируем по близости к целевой калорийности
    meals = (
        query.filter(Meal.calories <= remaining_calories + 50)
        .order_by(func.abs(Meal.calories - target_for_meal))
        .limit(limit)
        .all()
    )

    return [
        {
            'id': m.id,
            'day_number': m.day_number,
            'meal_type': m.meal_type,
            'title': m.title,
            'calories': m.calories,
            'protein': m.protein,
            'fats': m.fats,
            'carbs': m.carbs,
            'site_url': m.site_url
        }
        for m in meals
    ]


def recommend_asanas(user: User, limit: int = 5) -> list:
    """
    Подбирает комплекс асан под цель пользователя с учетом его противопоказаний.
    """
    # Маппинг целей пользователя к направленности асан
    goal_mapping = {
        'lose_weight': 'weight_loss',
        'maintain': 'balance',
        'gain_weight': 'strength',
        'stress_relief': 'stress_relief'
    }
    target_tag = goal_mapping.get(user.goal, 'balance')

    # Выбираем асаны под цель (или универсальные для баланса)
    asanas = Asana.query.filter(
        Asana.target_goal.in_([target_tag, 'balance'])
    ).all()

    # Разбираем противопоказания пользователя в список (например, ['knees', 'back_pain'])
    user_limits = []
    if user.limitations:
        user_limits = [item.strip().lower() for item in user.limitations.split(',') if item.strip()]

    safe_asanas = []
    for asana in asanas:
        asana_contras = [c.strip().lower() for c in (asana.contraindications or '').split(',') if c.strip()]
        
        # Если есть пересечение между ограничениями человека и противопоказаниями асаны — пропускаем её
        if any(limit_item in asana_contras for limit_item in user_limits):
            continue

        safe_asanas.append({
            'id': asana.id,
            'title': asana.title,
            'sanskrit_name': asana.sanskrit_name,
            'difficulty': asana.difficulty,
            'target_goal': asana.target_goal,
            'duration_minutes': asana.duration_minutes,
            'site_url': asana.site_url
        })

        if len(safe_asanas) >= limit:
            break

    return safe_asanas
