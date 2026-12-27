from datetime import datetime, date
from werkzeug.security import generate_password_hash, check_password_hash
from app import db


class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    name = db.Column(db.String(80), nullable=True)

    # Антропометрия и особенности
    gender = db.Column(db.String(10), nullable=True)          # 'male' или 'female'
    age = db.Column(db.Integer, nullable=True)
    height = db.Column(db.Float, nullable=True)               # в см
    weight = db.Column(db.Float, nullable=True)               # в кг
    activity_level = db.Column(db.String(20), default='light') # sedentary, light, moderate, active
    goal = db.Column(db.String(30), default='maintain')       # lose_weight, maintain, gain_weight, stress_relief
    limitations = db.Column(db.String(255), nullable=True)    # например: 'back_pain, knees' (противопоказания)

    # Рассчитанная дневная норма
    daily_calorie_target = db.Column(db.Integer, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Связь с дневником по дням
    logs = db.relationship('DailyLog', backref='user', lazy=True, cascade='all, delete-orphan')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


class DailyLog(db.Model):
    __tablename__ = 'daily_logs'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    log_date = db.Column(db.Date, default=date.today, nullable=False)

    calories_consumed = db.Column(db.Integer, default=0)
    current_weight = db.Column(db.Float, nullable=True)
    completed_meals = db.Column(db.Text, default='')   # ID или названия съеденных блюд за день
    completed_asanas = db.Column(db.Text, default='')  # ID или названия выполненных асан за день
    notes = db.Column(db.String(255), nullable=True)

    # У одного пользователя только одна сводная запись на конкретную дату
    __table_args__ = (db.UniqueConstraint('user_id', 'log_date', name='_user_date_uc'),)


class Meal(db.Model):
    __tablename__ = 'meals'

    id = db.Column(db.Integer, primary_key=True)
    day_number = db.Column(db.Integer, nullable=True)       # День из меню (1..30)
    meal_type = db.Column(db.String(20), nullable=False)    # 'breakfast', 'lunch', 'dinner'
    title = db.Column(db.String(150), nullable=False)
    calories = db.Column(db.Integer, nullable=False)
    protein = db.Column(db.Float, default=0.0)
    fats = db.Column(db.Float, default=0.0)
    carbs = db.Column(db.Float, default=0.0)
    site_url = db.Column(db.String(255), nullable=True)     # Ссылка на рецепт на yogafuture.ru


class Asana(db.Model):
    __tablename__ = 'asanas'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    sanskrit_name = db.Column(db.String(150), nullable=True)
    difficulty = db.Column(db.String(20), default='beginner') # beginner, intermediate, advanced
    target_goal = db.Column(db.String(50), nullable=False)    # lose_weight, flexibility, back_pain, stress_relief
    contraindications = db.Column(db.String(255), default='') # Кому нельзя (например: 'knees, pregnancy')
    duration_minutes = db.Column(db.Integer, default=5)
    site_url = db.Column(db.String(255), nullable=True)       # Ссылка на разбор на yogafuture.ru
