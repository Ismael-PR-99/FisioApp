# Backend Django - Gestión de Usuarios

## Requisitos
- Python 3.11+
- PostgreSQL

## Variables de entorno
- DJANGO_SECRET_KEY
- DJANGO_DEBUG
- DJANGO_ALLOWED_HOSTS (separado por comas)
- POSTGRES_DB
- POSTGRES_USER
- POSTGRES_PASSWORD
- POSTGRES_HOST
- POSTGRES_PORT

## Instalación
1. Instalar dependencias: `pip install -r requirements.txt`
2. Crear base de datos y configurar variables de entorno
3. Ejecutar migraciones: `python manage.py makemigrations && python manage.py migrate`
4. Crear superusuario: `python manage.py createsuperuser`
5. Levantar servidor: `python manage.py runserver`

## Endpoints
- POST /api/auth/token/
- POST /api/auth/token/refresh/
- CRUD usuarios: /api/users/
