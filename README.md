
# HUERTO ESCOLAR

## Descripción

Huerto Escolar es una aplicación web desarrollada con Django y Python.
Su propósito es permitir que los usuarios registren y consulten
información sobre sus cultivos, incluyendo su nombre, especie,
fecha de siembra y notas.

## Objetivo

Promover el aprendizaje sobre el cuidado de las plantas y facilitar
el registro organizado de cultivos mediante una plataforma digital.

## Tecnologías utilizadas

- Python
- Django
- HTML
- CSS
- SQLite
- Visual Studio Code

## Funcionalidades

- Página principal.
- Registro de usuarios.
- Inicio y cierre de sesión.
- Registro de cultivos.
- Consulta de cultivos.
- Visualización de detalles.
- Separación de cultivos por propietario.
- Panel de administración.

## Instalación

1. Descargar o clonar el proyecto.
2. Abrir la carpeta en Visual Studio Code.
3. Crear un entorno virtual:

   python -m venv .venv

4. Activar el entorno virtual en Windows:

   .venv\Scripts\activate

5. Instalar las dependencias:

   pip install -r requirements.txt

6. Crear las tablas:

   python manage.py migrate

7. Crear un administrador:

   python manage.py createsuperuser

8. Iniciar el servidor:

   python manage.py runserver

9. Abrir en el navegador:

   http://127.0.0.1:8000/

## Autora

Proyecto académico Huerto Escolar.
