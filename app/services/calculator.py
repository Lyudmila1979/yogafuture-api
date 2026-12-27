def calculate_daily_nutrition(gender: str, age: int, height: float, weight: float, activity_level: str, goal: str) -> dict:
    """
    Рассчитывает дневную норму калорий и БЖУ по формуле Миффлина — Сан Жеора
    с учетом уровня активности и цели пользователя.
    """
    # 1. Базовый обмен веществ (BMR)
    if gender == 'male':
        bmr = (10 * weight) + (6.25 * height) - (5 * age) + 5
    else:
        bmr = (10 * weight) + (6.25 * height) - (5 * age) - 161

    # 2. Коэффициенты физической активности
    activity_multipliers = {
        'sedentary': 1.2,    # Сидячий образ жизни, редкие практики
        'light': 1.375,      # Легкая активность (йога 1-3 раза в неделю)
        'moderate': 1.55,    # Умеренная активность (практики 3-5 раз в неделю)
        'active': 1.725      # Высокая активность (ежедневная интенсивная практика)
    }
    multiplier = activity_multipliers.get(activity_level, 1.375)
    tdee = bmr * multiplier  # Общий расход калорий за день

    # 3. Корректировка под цель пользователя
    if goal == 'lose_weight':
        target_calories = tdee * 0.85   # Мягкий дефицит 15%
    elif goal == 'gain_weight':
        target_calories = tdee * 1.15   # Профицит 15%
    else:
        # Для 'maintain' (поддержание) и 'stress_relief' (антистресс) оставляем норму
        target_calories = tdee

    # Устанавливаем безопасный минимум калорий
    min_calories = 1400 if gender == 'male' else 1200
    target_calories = max(int(round(target_calories)), min_calories)

    # 4. Расчет БЖУ (в граммах) для сбалансированного йога-рациона
    protein_grams = round((target_calories * 0.25) / 4)   # 25% белки (4 ккал/г)
    fats_grams = round((target_calories * 0.30) / 9)      # 30% жиры (9 ккал/г)
    carbs_grams = round((target_calories * 0.45) / 4)     # 45% углеводы (4 ккал/г)

    return {
        'bmr': round(bmr),
        'tdee': round(tdee),
        'daily_calorie_target': target_calories,
        'macros': {
            'protein': protein_grams,
            'fats': fats_grams,
            'carbs': carbs_grams
        }
    }
