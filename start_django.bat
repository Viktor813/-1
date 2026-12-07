@echo off
cd django_core
python manage.py makemigrations rental
python manage.py migrate
python manage.py runserver 127.0.0.1:8000
pause
