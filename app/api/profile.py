from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import User
from app.services.calculator import calculate_daily_nutrition

profile_bp = Blueprint('profile', __name__, url_prefix='/api/profile')


@profile_bp.route('', methods=['GET'])
@jwt_required()
def get_profile():
    user_id = int(get_jwt_identity())
    user = User.query.get_or_404(user_id)

    return jsonify({
        'id': user.id,
        'email': user.email,
        'name': user.name,
        'gender': user.gender,
        'age': user.age,
        'height': user.height,
        'weight': user.weight,
        'activity_level': user.activity_level,
        'goal': user.goal,
        'limitations': user.limitations,
        'daily_calorie_target': user.daily_calorie_target
    }), 200


@profile_bp.route('', methods=['PUT', 'POST'])
@jwt_required()
def update_profile():
    user_id = int(get_jwt_identity())
    user = User.query.get_or_404(user_id)
    data = request.get_json() or {}

    # Обновляем анкету
    user.name = data.get('name', user.name)
    user.gender = data.get('gender', user.gender or 'female')
    user.age = int(data['age']) if 'age' in data else user.age
    user.height = float(data['height']) if 'height' in data else user.height
    user.weight = float(data['weight']) if 'weight' in data else user.weight
    user.activity_level = data.get('activity_level', user.activity_level)
    user.goal = data.get('goal', user.goal)
    user.limitations = data.get('limitations', user.limitations)

    # Проверяем, хватает ли данных для расчета калорий
    if not all([user.gender, user.age, user.height, user.weight]):
        db.session.commit()
        return jsonify({'message': 'Профиль обновлен. Заполните пол, возраст, рост и вес для расчета нормы калорий.'}), 200

    nutrition = calculate_daily_nutrition(
        gender=user.gender,
        age=user.age,
        height=user.height,
        weight=user.weight,
        activity_level=user.activity_level,
        goal=user.goal
    )
    user.daily_calorie_target = nutrition['daily_calorie_target']
    db.session.commit()

    return jsonify({
        'message': 'Профиль и норма калорий обновлены',
        'nutrition_plan': nutrition
    }), 200
