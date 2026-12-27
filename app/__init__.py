import os
from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager
from flask_cors import CORS
from dotenv import load_dotenv
from flasgger import Swagger


load_dotenv()

db = SQLAlchemy()
migrate = Migrate()
jwt = JWTManager()

def create_app():
    app = Flask(__name__)
    
    # Конфигурация из .env
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')
    app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///yogafuture.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # Инициализация расширений
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    CORS(app)  # Разрешаем запросы с вашего будущего фронтенда

    # Настройка интерактивной документации Swagger UI
    app.config['SWAGGER'] = {
        'title': 'YogaFuture Nutrition & Asana API',
        'uiversion': 3,
        'securityDefinitions': {
            'Bearer': {
                'type': 'apiKey',
                'name': 'Authorization',
                'in': 'header',
                'description': 'Введите токен в формате: Bearer <ваш_JWT_токен>'
            }
        }
    }
    Swagger(app)

    # Тестовый эндпоинт для проверки работы API
    @app.route('/api/health', methods=['GET'])
    def health_check():
        return jsonify({
            "status": "ok",
            "message": "YogaFuture API is running"
        }), 200
        
    
    # Регистрация модулей API (Blueprints)
    from app.api.auth import auth_bp
    from app.api.profile import profile_bp
    from app.api.tracker import tracker_bp
    from app.api.recommendations import recommendations_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(profile_bp)
    app.register_blueprint(tracker_bp)
    app.register_blueprint(recommendations_bp)

    # Импортируем модели для регистрации в SQLAlchemy
    from app import models
    return app
