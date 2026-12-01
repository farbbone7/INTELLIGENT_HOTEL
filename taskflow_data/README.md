# TaskFlow Data 3.0 – Módulo 3

Aplicación Django para registrar tareas en SQLite mediante Django ORM e integrar una API REST con Django REST Framework.

## Requisitos
- Python 3.10 o superior
- Django 5.2.19
- Django REST Framework 3.16.1

## Instalación
Desde esta carpeta y con el entorno virtual activado:

```powershell
pip install -r requirements.txt
python manage.py migrate
python manage.py test
python manage.py runserver
```

Abrir `http://127.0.0.1:8000/`.

## Funcionalidades web
- Consultar tareas guardadas.
- Crear tareas con descripción obligatoria.
- Ver estado y fecha de creación.
- Persistencia real en SQLite.

## Modelo Tarea
- `id`: identificador automático.
- `descripcion`: texto de hasta 255 caracteres.
- `estado`: pendiente, en progreso o completada.
- `fecha_creacion`: fecha y hora automática.

## API REST
Base: `http://127.0.0.1:8000/api/tareas/`

| Método | Endpoint | Acción |
|---|---|---|
| GET | `/api/tareas/` | Listar tareas |
| POST | `/api/tareas/` | Crear tarea |
| GET | `/api/tareas/{id}/` | Consultar una tarea |
| PUT | `/api/tareas/{id}/` | Actualizar todos los campos editables |
| PATCH | `/api/tareas/{id}/` | Actualizar parcialmente |
| DELETE | `/api/tareas/{id}/` | Eliminar tarea |

Ejemplo JSON para crear:
```json
{
  "descripcion": "Preparar informe semanal",
  "estado": "pendiente"
}
```

Estados permitidos: `pendiente`, `en_progreso`, `completada`.

## Administración
Crear un superusuario con `python manage.py createsuperuser` y entrar a `/admin/`.
