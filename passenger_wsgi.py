import os
import sys

# Подключаем виртуальное окружение на сервере
INTERP = os.path.join(os.getcwd(), "venv", "bin", "python")
if sys.executable != INTERP:
    os.execl(INTERP, INTERP, *sys.argv)

sys.path.insert(0, os.getcwd())
from app import create_app

application = create_app()
