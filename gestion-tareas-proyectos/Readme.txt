# Sistema de Gestión de Tareas y Proyectos

Proyecto desarrollado por: **Tu Nombre**

Sistema web desarrollado con Django para la gestión de tareas, proyectos y equipos de trabajo.

## Características

- ✅ Gestión de tareas con estados (pendiente, en proceso, completada)
- 📁 Organización por proyectos
- 👥 Gestión de grupos de trabajo
- 💬 Sistema de comentarios en tareas
- 📎 Adjuntar archivos a tareas
- 📊 Reportes y estadísticas
- 👤 Gestión de usuarios con diferentes roles (empleado, líder, administrador, gerencia)

## Tecnologías Utilizadas

- Python 3.14
- Django 5.2.8
- SQLite
- HTML/CSS

## Instalación

1. Navegar a la carpeta del proyecto:
```bash
cd gestion-tareas-proyectos/crud_example
```

2. Crear y activar entorno virtual:
```bash
python -m venv venv
venv\Scripts\activate  # Windows
```

3. Instalar Django:
```bash
pip install django
```

4. Ejecutar migraciones:
```bash
python manage.py migrate
```

5. Crear superusuario (opcional):
```bash
python manage.py createsuperuser
```

6. Ejecutar servidor:
```bash
python manage.py runserver
```

7. Acceder a: `http://127.0.0.1:8000/`

## Estructura del Proyecto

- **Dashboard**: Vista general de tareas y estadísticas
- **Proyectos**: CRUD de proyectos
- **Grupos**: Gestión de equipos de trabajo
- **Tareas**: CRUD completo con comentarios y archivos adjuntos
- **Usuarios**: Gestión de empleados y perfiles
- **Reportes**: Estadísticas y descargas

## Credenciales de Prueba

(Si creaste usuarios de prueba, listarlos aquí)

## Autor

Tu Nombre - Ingeniería de Software - Universidad XYZ