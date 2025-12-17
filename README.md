# 🌟 Sistema de Gestión de Voluntariado - Django

> Proyecto desarrollado para el módulo M7_AE6_ABPRO - Aplicación web Django con CRUD completo

## 📋 Descripción del Proyecto

Aplicación web desarrollada en Django para gestionar voluntarios y eventos de una organización sin fines de lucro. El sistema permite registrar voluntarios, crear eventos comunitarios y asignar voluntarios a diferentes actividades.

## ✨ Características Principales

- ✅ **CRUD completo** para Voluntarios y Eventos
- ✅ **Relación Many-to-Many** entre voluntarios y eventos
- ✅ **Panel de administración** de Django configurado
- ✅ **Interfaz responsiva** con Bootstrap 5
- ✅ **Validación de formularios** con token CSRF
- ✅ **Mensajes de confirmación** para operaciones CRUD
- ✅ **Diseño moderno** con iconos de Bootstrap Icons

## 🛠️ Tecnologías Utilizadas

- **Backend:** Python 3.x, Django 5.x
- **Base de datos:** SQLite (desarrollo)
- **Frontend:** HTML5, CSS3, Bootstrap 5
- **Iconos:** Bootstrap Icons

## 📦 Estructura del Proyecto

```
M7_AE6_ABPRO_sistema-gestion-voluntariado-django/
│
├── gestion_voluntariado/          # Configuración principal del proyecto
│   ├── __init__.py
│   ├── settings.py                # Configuración de Django
│   ├── urls.py                    # URLs principales
│   ├── wsgi.py
│   └── asgi.py
│
├── voluntarios/                   # Aplicación principal
│   ├── migrations/                # Migraciones de base de datos
│   ├── templates/voluntarios/     # Templates HTML
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── lista_voluntarios.html
│   │   ├── lista_eventos.html
│   │   ├── form_voluntario.html
│   │   ├── form_evento.html
│   │   └── confirmar_eliminar.html
│   ├── static/voluntarios/        # Archivos estáticos
│   │   ├── css/
│   │   └── js/
│   ├── __init__.py
│   ├── admin.py                   # Configuración del admin
│   ├── models.py                  # Modelos de datos
│   ├── views.py                   # Vistas y lógica
│   ├── urls.py                    # URLs de la aplicación
│   └── apps.py
│
├── venv/                          # Entorno virtual (no se sube a Git)
├── db.sqlite3                     # Base de datos (no se sube a Git)
├── manage.py                      # Script de gestión de Django
├── setup.py                       # Script de automatización
├── requirements.txt               # Dependencias del proyecto
├── .gitignore
└── README.md                      # Este archivo
```

## 🚀 Instalación y Configuración

### Opción 1: Instalación Automática (Recomendada)

1. **Descargar el proyecto:**
```bash
git clone https://github.com/Jotaem/M7_AE6_ABPRO_sistema-gestion-voluntariado-django.git
cd M7_AE6_ABPRO_sistema-gestion-voluntariado-django
```

2. **Ejecutar el script de setup:**
```bash
python setup.py
```

3. **Activar el entorno virtual:**
```bash
# En Windows:
venv\Scripts\activate

# En Linux/Mac:
source venv/bin/activate
```

4. **Aplicar migraciones:**
```bash
python manage.py makemigrations
python manage.py migrate
```

5. **Crear superusuario:**
```bash
python manage.py createsuperuser
```

6. **Ejecutar el servidor:**
```bash
python manage.py runserver
```

### Opción 2: Instalación Manual

```bash
# 1. Crear entorno virtual
python -m venv venv

# 2. Activar entorno virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 3. Instalar Django
pip install django

# 4. Crear proyecto
django-admin startproject gestion_voluntariado .

# 5. Crear aplicación
python manage.py startapp voluntarios

# 6. Aplicar migraciones
python manage.py makemigrations
python manage.py migrate

# 7. Crear superusuario
python manage.py createsuperuser

# 8. Ejecutar servidor
python manage.py runserver
```

## 📖 Uso del Sistema

### Acceso a la Aplicación

- **Página principal:** http://localhost:8000/
- **Panel de administración:** http://localhost:8000/admin/
- **Lista de voluntarios:** http://localhost:8000/voluntarios/
- **Lista de eventos:** http://localhost:8000/eventos/

### Funcionalidades Implementadas

#### Gestión de Voluntarios
- ✅ **Listar:** Ver todos los voluntarios registrados
- ✅ **Crear:** Registrar nuevos voluntarios con nombre, email y teléfono
- ✅ **Editar:** Actualizar información de voluntarios existentes
- ✅ **Eliminar:** Eliminar voluntarios con confirmación previa

#### Gestión de Eventos
- ✅ **Listar:** Ver todos los eventos organizados
- ✅ **Crear:** Crear nuevos eventos con título, descripción, fecha y asignación de voluntarios
- ✅ **Editar:** Actualizar información de eventos y reasignar voluntarios
- ✅ **Eliminar:** Eliminar eventos con confirmación previa

## 🎯 Ejercicios Implementados

### ✅ Ejercicio 1: Creación de Aplicación Django
- Proyecto Django creado: `gestion_voluntariado`
- Aplicación creada: `voluntarios`
- Modelos registrados en `admin.py`

### ✅ Ejercicio 2: Interacción entre Aplicaciones, Modelos y Vistas
- Vistas implementadas en `views.py`
- Templates HTML creados con Bootstrap 5
- Lógica de negocio implementada

### ✅ Ejercicio 3: Token CSRF
- `{% csrf_token %}` incluido en todos los formularios
- Protección contra ataques CSRF implementada

### ✅ Ejercicio 4: Enrutamiento
- URLs definidas en `urls.py` de la aplicación
- URLs incluidas en el proyecto principal
- Uso de `path()` para todas las rutas

### ✅ Ejercicio 5: Parámetros en Enrutamiento
- Rutas dinámicas con `<int:id>` implementadas
- Vistas que reciben y procesan el ID correctamente

### ✅ Ejercicio 6: Selección de Registros
- `Voluntario.objects.all()` implementado
- `Evento.objects.all()` implementado
- Listados completos funcionando

### ✅ Ejercicio 7: Creación de Registros
- Formularios HTML para crear voluntarios y eventos
- Lógica de creación en las vistas
- Validación de datos implementada

### ✅ Ejercicio 8: Modificación de Registros
- Formularios prellenados con datos existentes
- `get_object_or_404()` para recuperar registros
- Actualización de datos funcionando

### ✅ Ejercicio 9: Eliminación de Registros
- Vista de confirmación antes de eliminar
- Eliminación segura con POST
- Redirección después de eliminar

## 🗄️ Modelos de Datos

### Modelo Voluntario
```python
- nombre: CharField (max 255)
- email: EmailField (único)
- telefono: CharField (max 15, opcional)
- fecha_registro: DateTimeField (auto)
```

### Modelo Evento
```python
- titulo: CharField (max 255)
- descripcion: TextField
- fecha: DateField
- voluntarios: ManyToManyField (relación con Voluntario)
```

## 🔐 Panel de Administración

El panel de administración de Django está configurado con:
- Gestión completa de voluntarios y eventos
- Búsqueda por campos relevantes
- Filtros por fecha
- Interfaz personalizada para relaciones Many-to-Many

## 📸 Capturas de Pantalla

*(Agregar capturas de pantalla del sistema funcionando)*

## 👥 Equipo de Desarrollo

- **Integrantes:** [Nombres de los integrantes del equipo]
- **Módulo:** M7 - Desarrollo Full Stack con Python
- **Actividad:** AE6 - ABPRO Ejercicio Grupal

## 📝 Requisitos Técnicos Cumplidos

- [x] Proyecto Django funcional
- [x] Aplicación con modelos Voluntario y Evento
- [x] CRUD completo implementado
- [x] Admin configurado
- [x] Templates HTML con Bootstrap
- [x] Token CSRF en formularios
- [x] URLs con parámetros dinámicos
- [x] Relación Many-to-Many funcionando
- [x] Validación de formularios
- [x] Mensajes de confirmación

## 🐛 Solución de Problemas

### Error al ejecutar migraciones
```bash
python manage.py migrate --run-syncdb
```

### Error de permisos en Windows
```bash
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Puerto 8000 ocupado
```bash
python manage.py runserver 8080
```

## 📚 Recursos Adicionales

- [Documentación oficial de Django](https://docs.djangoproject.com/)
- [Bootstrap 5 Documentation](https://getbootstrap.com/docs/5.0/)
- [Bootstrap Icons](https://icons.getbootstrap.com/)

## 📄 Licencia

Este proyecto es de uso académico para el módulo M7_AE6_ABPRO.

## 🤝 Contribuciones

Este es un proyecto académico. Para sugerencias o mejoras, contactar al equipo de desarrollo.

---

**Desarrollado con ❤️ para el módulo M7 - Desarrollo Full Stack con Python**