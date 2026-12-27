from app.services.calculator import calculate_daily_nutrition

def test_lose_weight_calculation():
    result = calculate_daily_nutrition(
        gender='female',
        age=30,
        height=165,
        weight=60,
        activity_level='light',
        goal='lose_weight'
    )
    
    assert result['daily_calorie_target'] == 1543

    assert result['macros']['protein'] > 0

def test_minimum_safe_calories_floor():
    # Проверяем, что алгоритм не опускает калории ниже безопасного порога (1200 для женщин)
    result = calculate_daily_nutrition(
        gender='female',
        age=50,
        height=150,
        weight=42,
        activity_level='sedentary',
        goal='lose_weight'
    )
    assert result['daily_calorie_target'] == 1200
