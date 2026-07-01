# LLM Proxy Service (FastAPI + OpenRouter)

Защищённый API для взаимодействия с LLM через OpenRouter с JWT-аутентификацией.

## Установка и запуск

1. Клонировать репозиторий

2. Установить uv (если ещё не установлен):
   ```bash
   pip install uv
  
3. Инициализация проекта
   ```bash
   uv init 
  
4. Создание виртуального окружения
   ```bash 
   uv venv
  
5. Активировать виртуальное окружение
   ```bash 
   source .venv/bin/activate # MacOS/Linux
   .venv\Scripts\activate.bat # Windows
   
6. Установка зависимостей
   ```bash
   uv pip install -r <(uv pip compile pyproject.toml)

7. Добавление своего .env
Нужно создать .env на примере .env.example где надо добавить свой токен от OpenRouter (OPENROUTER_API_KEY)

8. Запуск проекта
   ```bash
   uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   
## Скрины работы каждого эндпоинта

1. Регистрация
![img.png](photos/register.png)
2. Логин и генерация токена
![img.png](photos/login.png)
3. Авторизация через swagger
![img.png](photos/authorization.png)
4. Вызов POST /chat
![img_3.png](photos/post.png)
5. Получение истории через GET /chat/history
![img_4.png](photos/history.png)
6. Удаление истории через DELETE /chat/history
![img_5.png](photos/delete1.png)
![img_6.png](photos/delete2.png)