# Mentora — plataforma de bienestar y salud mental

Aplicación web en Django para gestionar citas con profesionales de salud mental. Cada usuario se registra, agenda sus citas, las edita, las marca como completadas o las elimina, y solo puede ver y modificar las suyas.

## Funcionalidades

- Registro, inicio y cierre de sesión con el sistema de autenticación de Django.
- Agenda de citas: crear, ver detalle, editar, completar y eliminar.
- Listados separados de citas pendientes y completadas.
- Secciones de seguimiento, recursos de autoayuda y telepsicología (páginas informativas).
- Modelo de datos preparado para registro de estado de ánimo, recursos y notificaciones.

## Seguridad

- Todas las vistas de citas exigen sesión (`@login_required`).
- Las consultas filtran por `user=request.user`, así que acceder a una cita ajena devuelve 404.
- Completar y eliminar citas solo se permite por `POST` (con token CSRF).
- `SECRET_KEY`, `DEBUG` y `ALLOWED_HOSTS` se leen de variables de entorno; no hay secretos en el código.

## Stack

Python 3.11+ · Django 5.1 · SQLite · Bootstrap

## Instalación (Windows, CMD)

```cmd
git clone https://github.com/fabnupi23/salud_mental.git
cd salud_mental
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

set DJANGO_DEBUG=True
set DJANGO_SECRET_KEY=una-clave-larga-y-aleatoria

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

En Linux o macOS use `source venv/bin/activate` y `export VARIABLE=valor`. Las variables disponibles están en `.env.example`.

Abra http://127.0.0.1:8000/.

## Pruebas

```cmd
set DJANGO_DEBUG=True
python manage.py test mentals
```

Las pruebas verifican el control de acceso: autenticación obligatoria, aislamiento de citas entre usuarios y métodos HTTP permitidos.

## Estructura

```
saludmental/   Configuración del proyecto (settings, urls)
mentals/       App principal: modelos, vistas, formularios, plantillas y pruebas
```

## Autor

Fabián Núñez · [@fabnupi23](https://github.com/fabnupi23)
