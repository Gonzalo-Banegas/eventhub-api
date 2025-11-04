# EventHub API

Este proyecto corresponde a la actividad práctica evaluativa del 2do parcial. Se trata de una API RESTful desarrollada en Django para la gestión de eventos, asistentes y comentarios, aplicando principios REST, buenas prácticas de diseño y documentación Swagger.

## Objetivo

La API permite:

- Crear, listar, modificar y eliminar eventos.
- Registrar asistentes a eventos.
- Crear y consultar comentarios asociados a eventos.
- Aplicar paginación, filtrado y ordenamiento en los recursos anidados.
- Controlar errores y validar campos obligatorios.
- Documentar los endpoints mediante Swagger.

## Tecnologías utilizadas

- Python 3.11+
- Django 4.x
- Django REST Framework
- drf-yasg (para Swagger)
- SQLite como base de datos por defecto

## Instalación y ejecución

1. Clonar el repositorio:

```bash
git clone https://github.com/Gonzalo-Banegas/eventhub-api.git
cd eventhub-api
 ```
2. Crear un entorno virtual:
 ```bash
  python -m venv env
source env/bin/activate  # Linux/macOS
env\Scripts\activate     # Windows
```
3. Instalar dependencias:
```bash
pip install -r requirements.txt
```
4. Aplicar migraciones:
```bash
python manage.py makemigrations
python manage.py migrate
```
5. Ejecutar servidor:
  ```bash
 python manage.py runserver
```
6. Acceder a la documenytacion de Swagger:
   http://127.0.0.1:8000/swagger/

## Endpoints principales:
/v1/eventos → GET, POST

/v1/eventos/<id> → GET, PATCH, DELETE

/v1/eventos/<id>/asistentes → GET, POST

/v1/eventos/<id>/comentarios → GET, POST

## Paginación y filtrado
Comentarios: ?limit=10&offset=0

Asistentes: ordenamiento por nombre

Eventos: filtrado por ubicación ?ubicacion=

## Manejo de errores
400 Bad Request → campos obligatorios faltantes

404 Not Found → recurso inexistente

401 Unauthorized → token inválido o ausente

## Documentación
La documentación Swagger incluye:

Parámetros de consulta

Esquemas de respuesta con estructura de paginación (meta, data)

Códigos de error esperados

Descripción de cada endpoint












