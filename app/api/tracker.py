from datetime import datetime, date
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import User, DailyLog

tracker_bp = Blueprint('tracker', __name__, url_prefix='/api/tracker')


@tracker_bp.route('/log', methods=['POST'])
@jwt_required()
def add_daily_log():
    user_id = int(get_jwt_identity())
    user = User.query.get_or_404(user_id)
    data = request.get_json() or {}

    # Дата записи (по умолчанию — сегодня)
    date_str = data.get('date')
    if date_str:
        try:
            log_date = datetime.strptime(date_str, '%Y-%m-%d').date()
        except ValueError:
            return jsonify({'error': 'Неверный формат даты. Используйте ГГГГ-ММ-ДД'}), 400
    else:
        log_date = date.today()

    # Ищем существующую запись за этот день или создаем новую
    daily_log = DailyLog.query.filter_by(user_id=user_id, log_date=log_date).first()
    if not daily_log:
        daily_log = DailyLog(user_id=user_id, log_date=log_date, calories_consumed=0)
        db.session.add(daily_log)

    # Прибавляем калории за прием пищи
    added_calories = int(data.get('calories', 0))
    daily_log.calories_consumed += added_calories

    # Добавляем название блюда в список за день
    meal_title = data.get('meal_title', '').strip()
    if meal_title:
        existing_meals = [m for m in (daily_log.completed_meals or '').split(';') if m]
        existing_meals.append(f"{meal_title} ({added_calories} ккал)")
        daily_log.completed_meals = ';'.join(existing_meals)

    # Добавляем выполненную асану
    asana_title = data.get('asana_title', '').strip()
    if asana_title:
        existing_asanas = [a for a in (daily_log.completed_asanas or '').split(';') if a]
        existing_asanas.append(asana_title)
        daily_log.completed_asanas = ';'.join(existing_asanas)

    # Обновляем вес за день (и в основном профиле, если запись за сегодня)
    if 'current_weight' in data and data['current_weight']:
        weight_val = float(data['current_weight'])
        daily_log.current_weight = weight_val
        if log_date == date.today():
            user.weight = weight_val

    if 'notes' in data:
        daily_log.notes = data['notes']

    db.session.commit()

    target = user.daily_calorie_target or 2000
    remaining = max(target - daily_log.calories_consumed, 0)

    return jsonify({
        'message': 'Запись сохранена',
        'date': daily_log.log_date.isoformat(),
        'calories_consumed': daily_log.calories_consumed,
        'daily_target': target,
        'remaining_calories': remaining,
        'completed_meals': daily_log.completed_meals.split(';') if daily_log.completed_meals else [],
        'completed_asanas': daily_log.completed_asanas.split(';') if daily_log.completed_asanas else []
    }), 200


@tracker_bp.route('/history', methods=['GET'])
@jwt_required()
def get_history():
    user_id = int(get_jwt_identity())
    user = User.query.get_or_404(user_id)

    # Возвращаем последние 30 дней записей от новых к старым
    logs = (
        DailyLog.query.filter_by(user_id=user_id)
        .order_by(DailyLog.log_date.desc())
        .limit(30)
        .all()
    )

    target = user.daily_calorie_target or 2000
    history_data = [
        {
            'date': log.log_date.isoformat(),
            'calories_consumed': log.calories_consumed,
            'daily_target': target,
            'current_weight': log.current_weight,
            'completed_meals': log.completed_meals.split(';') if log.completed_meals else [],
            'completed_asanas': log.completed_asanas.split(';') if log.completed_asanas else [],
            'notes': log.notes
        }
        for log in logs
    ]

    return jsonify({'history': history_data}), 200
