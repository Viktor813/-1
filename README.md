# Сервис проката транспорта (Go Прокат)

Проект состоит из двух независимых сервисов:
1. `flask_billing` — микросервис тарификации (порт 5001).
2. `django_core` — основное веб-приложение с базой данных и интерфейсом в стиле Яндекс Go (порт 8000).

## Инструкция по запуску

1. Установите зависимости:
   pip install -r requirements.txt

2. Запустите микросервис тарификации (Терминал 1 или start_flask.bat):
   cd flask_billing
   python app.py

3. Запустите основное приложение (Терминал 2 или start_django.bat):
   cd django_core
   python manage.py makemigrations rental
   python manage.py migrate
   python manage.py runserver 127.0.0.1:8000

4. Откройте в браузере: http://127.0.0.1:8000/
