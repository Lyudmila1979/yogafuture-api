from datetime import date
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models import User, DailyLog
from app.services.recommender import recommend_meals, recommend_asanas

recommendations_bp = Blueprint('recommendations', __name__, url_prefix='/api/recommendations')


@recommendations_bp.route('/daily', methods=['GET'])
@jwt_required()
def get_daily_recommendations():
        """ Получить персональные рекомендации по питанию и асанам на день
        ---
        tags:
        - Recommendations
        security:
        - Bearer: []
        parameters:
        - name: meal_type
            in: query
            type: string
            required: false
            description: Фильтр по приему пищи (breakfast, lunch, dinner)
        responses:
        200:
            description: Список рекомендованных блюд и безопасных асан
        400:
            description: Не заполнен профиль пользователя
        """

        user_id = int(get_jwt_identity())
        user = User.query.get_or_404(user_id)

        if not user.daily_calorie_target:
            return jsonify({'error': 'Сначала заполните параметры тела в профиле для расчета нормы калорий'}), 400

        # Смотрим, сколько уже съедено сегодня
        today_log = DailyLog.query.filter_by(user_id=user_id, log_date=date.today()).first()
        consumed_today = today_log.calories_consumed if today_log else 0
        remaining_calories = max(user.daily_calorie_target - consumed_today, 0)

        # Опциональный фильтр по приему пищи (?meal_type=dinner)
        meal_type = request.args.get('meal_type')

        suggested_meals = recommend_meals(remaining_calories=remaining_calories, meal_type=meal_type, limit=3)
        suggested_asanas = recommend_asanas(user=user, limit=5)

        return jsonify({
        'date': date.today().isoformat(),
        'goal': user.goal,
        'daily_calorie_target': user.daily_calorie_target,
        'calories_consumed': consumed_today,
        'remaining_calories': remaining_calories,
        'recommended_meals': suggested_meals,
        'recommended_asanas': suggested_asanas
    }), 200
