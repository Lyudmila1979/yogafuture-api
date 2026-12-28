import json
import os
from app import create_app, db
from app.models import Asana

# Путь к вашему локальному файлу asanas-data.json
ASANAS_JSON_PATH = r"C:\Users\Lyudm\OneDrive\Рабочий стол\Сайт ЙОГА\asanas-data.json"

def detect_goal(text: str) -> str:
    text = text.lower()
    if any(w in text for w in ['жиросжиг', 'похуд', 'активн', 'метаболизм', 'пресс', 'бедр']):
        return 'weight_loss'
    if any(w in text for w in ['позвоночник', 'спин', 'осанк', 'поясниц']):
        return 'back_pain'
    if any(w in text for w in ['расслабл', 'стресс', 'успокаив', 'дыхан', 'медитац']):
        return 'stress_relief'
    if any(w in text for w in ['сил', 'укрепл', 'вынослив']):
        return 'strength'
    return 'balance'

def detect_contraindications(contra_html: str) -> str:
    text = (contra_html or '').lower()
    tags = []
    if 'колен' in text:
        tags.append('knees')
    if any(w in text for w in ['спин', 'поясниц', 'позвоночник']):
        tags.append('back_pain')
    if 'давлен' in text:
        tags.append('high_pressure')
    if 'беремен' in text:
        tags.append('pregnancy')
    if 'запяст' in text:
        tags.append('wrist_pain')
    return ','.join(tags)

def run_import():
    if not os.path.exists(ASANAS_JSON_PATH):
        print(f"Файл не найден по пути: {ASANAS_JSON_PATH}")
        return

    with open(ASANAS_JSON_PATH, 'r', encoding='utf-8') as f:
        asanas_list = json.load(f)

    app = create_app()
    with app.app_context():
        # Очищаем тестовые асаны перед загрузкой настоящих с сайта
        Asana.query.delete()

        level_map = {'easy': 'beginner', 'medium': 'intermediate', 'hard': 'advanced'}
        imported_count = 0

        for item in asanas_list:
            combined_desc = f"{item.get('title', '')} {item.get('short_desc', '')} {item.get('full_desc', '')}"
            asana = Asana(
                title=item.get('title'),
                sanskrit_name=item.get('sanskrit'),
                difficulty=level_map.get(item.get('level', 'easy'), 'beginner'),
                target_goal=detect_goal(combined_desc),
                contraindications=detect_contraindications(item.get('contra', '')),
                duration_minutes=5,
                site_url=f"https://yogafuture.ru/asanas/{item.get('id')}"

            )
            db.session.add(asana)
            imported_count += 1

        db.session.commit()
        print(f"Успешно импортировано {imported_count} реальных асан с сайта yogafuture.ru!")

if __name__ == '__main__':
    run_import()
