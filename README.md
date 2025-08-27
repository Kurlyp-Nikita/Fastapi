# FastAPI App

Простое FastAPI приложение для демонстрации возможностей.

## Установка

1. Клонируйте репозиторий:
```bash
git clone https://github.com/Kurlyp-Nikita/Fastapi.git
cd Fastapi
```

2. Создайте виртуальное окружение:
```bash
python -m venv .venv
```

3. Активируйте виртуальное окружение:
```bash
# Windows
.venv\Scripts\Activate.ps1

# Linux/Mac
source .venv/bin/activate
```

4. Установите зависимости:
```bash
pip install fastapi uvicorn
```

## Запуск

```bash
uvicorn main:app --reload
```

Приложение будет доступно по адресу: http://localhost:8000

## API Endpoints

- `GET /` - Главная страница
- `GET /docs` - Автоматическая документация Swagger UI
- `GET /redoc` - Альтернативная документация ReDoc

## Технологии

- FastAPI
- Python 3.8+
- Uvicorn
