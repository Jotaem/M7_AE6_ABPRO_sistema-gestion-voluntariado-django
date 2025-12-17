#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Script completo de automatización para crear el proyecto de gestión de voluntariado.
Este script crea la estructura de carpetas, instala Django, configura la base de datos
y genera todos los archivos necesarios para una aplicación funcional.

Uso: python setup_script.py
"""

import os
import sys
import subprocess
import platform

def run_command(command, shell=False):
    """Ejecuta un comando en el sistema y maneja errores."""
    try:
        if isinstance(command, str) and not shell:
            command = command.split()
        
        # Ejecutar comando
        result = subprocess.run(
            command, 
            shell=shell, 
            check=True, 
            capture_output=True, 
            text=True
        )
        print(f"✓ {' '.join(command) if isinstance(command, list) else command}")
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"✗ Error al ejecutar: {command}")
        print(f"  Detalles: {e.stderr if e.stderr else e}")
        return None

def create_file(path, content):
    """Crea un archivo con el contenido especificado, asegurando que el directorio exista."""
    dir_path = os.path.dirname(path)
    if dir_path:
        os.makedirs(dir_path, exist_ok=True)
    
    try:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"✓ Creado archivo: {path}")
    except Exception as e:
        print(f"✗ Error creando archivo {path}: {e}")

def main():
    print("=" * 70)
    print("SETUP COMPLETO - PROYECTO GESTIÓN DE VOLUNTARIADO DJANGO")
    print("=" * 70)
    
    # 1. Detectar sistema operativo para comandos específicos
    is_windows = platform.system() == 'Windows'
    python_cmd = 'python' if is_windows else 'python3'
    
    print("\n[1/12] Creando entorno virtual (venv)...")
    run_command(f"{python_cmd} -m venv venv")
    
    # 2. Definir rutas a los ejecutables dentro del entorno virtual
    if is_windows:
        python_venv = os.path.join('venv', 'Scripts', 'python.exe')
        pip_venv = os.path.join('venv', 'Scripts', 'pip.exe')
    else:
        python_venv = os.path.join('venv', 'bin', 'python')
        pip_venv = os.path.join('venv', 'bin', 'pip')
    
    # Verificar que se creó el entorno
    if not os.path.exists(python_venv):
        print("✗ Error: No se pudo encontrar el ejecutable de Python en el entorno virtual.")
        return

    print("\n[2/12] Instalando Django en el entorno virtual...")
    run_command([pip_venv, 'install', 'django'])
    
    print("\n[3/12] Creando estructura del proyecto Django...")
    # Crear proyecto en el directorio actual (.)
    run_command([python_venv, '-m', 'django', 'startproject', 'gestion_voluntariado', '.'])
    
    print("\n[4/12] Creando aplicación 'voluntarios'...")
    run_command([python_venv, 'manage.py', 'startapp', 'voluntarios'])
    
    print("\n[5/12] Creando directorios para templates y estáticos...")
    os.makedirs('voluntarios/templates/voluntarios', exist_ok=True)
    os.makedirs('voluntarios/static/voluntarios/css', exist_ok=True)
    print("✓ Directorios creados correctamente")
    
    print("\n[6/12] Configurando settings.py...")
    settings_content = """from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = 'django-insecure-clave-de-desarrollo-cambiar-en-produccion'
DEBUG = True
ALLOWED_HOSTS = []

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'voluntarios',  # Nuestra app registrada
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'gestion_voluntariado.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'gestion_voluntariado.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'es-es'
TIME_ZONE = 'America/Santiago'
USE_I18N = True
USE_TZ = True
STATIC_URL = 'static/'
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
"""
    create_file('gestion_voluntariado/settings.py', settings_content)
    
    print("\n[7/12] Creando modelos (models.py)...")
    models_content = """from django.db import models

class Voluntario(models.Model):
    nombre = models.CharField(max_length=255, verbose_name="Nombre completo")
    email = models.EmailField(unique=True, verbose_name="Correo electrónico")
    telefono = models.CharField(max_length=15, blank=True, null=True, verbose_name="Teléfono")
    fecha_registro = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de registro")

    class Meta:
        verbose_name = "Voluntario"
        verbose_name_plural = "Voluntarios"
        ordering = ['-fecha_registro']

    def __str__(self):
        return self.nombre


class Evento(models.Model):
    titulo = models.CharField(max_length=255, verbose_name="Título del evento")
    descripcion = models.TextField(verbose_name="Descripción")
    fecha = models.DateField(verbose_name="Fecha del evento")
    voluntarios = models.ManyToManyField(Voluntario, related_name="eventos", blank=True, verbose_name="Voluntarios asignados")

    class Meta:
        verbose_name = "Evento"
        verbose_name_plural = "Eventos"
        ordering = ['-fecha']

    def __str__(self):
        return self.titulo
"""
    create_file('voluntarios/models.py', models_content)
    
    print("\n[8/12] Creando vistas (views.py)...")
    views_content = """from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Voluntario, Evento

def index(request):
    total_voluntarios = Voluntario.objects.count()
    total_eventos = Evento.objects.count()
    return render(request, 'voluntarios/index.html', {
        'total_voluntarios': total_voluntarios,
        'total_eventos': total_eventos,
    })

def lista_voluntarios(request):
    voluntarios = Voluntario.objects.all()
    return render(request, 'voluntarios/lista_voluntarios.html', {'voluntarios': voluntarios})

def crear_voluntario(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        email = request.POST.get('email')
        telefono = request.POST.get('telefono')
        if nombre and email:
            try:
                Voluntario.objects.create(nombre=nombre, email=email, telefono=telefono)
                messages.success(request, 'Voluntario creado exitosamente.')
                return redirect('lista_voluntarios')
            except Exception as e:
                messages.error(request, f'Error al crear: {e}')
        else:
            messages.error(request, 'Por favor completa todos los campos obligatorios.')
    return render(request, 'voluntarios/form_voluntario.html')

def editar_voluntario(request, id):
    voluntario = get_object_or_404(Voluntario, id=id)
    if request.method == 'POST':
        voluntario.nombre = request.POST.get('nombre')
        voluntario.email = request.POST.get('email')
        voluntario.telefono = request.POST.get('telefono')
        voluntario.save()
        messages.success(request, 'Voluntario actualizado exitosamente.')
        return redirect('lista_voluntarios')
    return render(request, 'voluntarios/form_voluntario.html', {'voluntario': voluntario})

def eliminar_voluntario(request, id):
    voluntario = get_object_or_404(Voluntario, id=id)
    if request.method == 'POST':
        voluntario.delete()
        messages.success(request, 'Voluntario eliminado exitosamente.')
        return redirect('lista_voluntarios')
    return render(request, 'voluntarios/confirmar_eliminar.html', {
        'objeto': voluntario, 'tipo': 'voluntario', 'url_cancelar': 'lista_voluntarios'
    })

def lista_eventos(request):
    eventos = Evento.objects.all()
    return render(request, 'voluntarios/lista_eventos.html', {'eventos': eventos})

def crear_evento(request):
    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        descripcion = request.POST.get('descripcion')
        fecha = request.POST.get('fecha')
        voluntarios_ids = request.POST.getlist('voluntarios')
        if titulo and descripcion and fecha:
            evento = Evento.objects.create(titulo=titulo, descripcion=descripcion, fecha=fecha)
            if voluntarios_ids:
                evento.voluntarios.set(voluntarios_ids)
            messages.success(request, 'Evento creado exitosamente.')
            return redirect('lista_eventos')
        else:
            messages.error(request, 'Por favor completa todos los campos obligatorios.')
    voluntarios = Voluntario.objects.all()
    return render(request, 'voluntarios/form_evento.html', {'voluntarios': voluntarios})

def editar_evento(request, id):
    evento = get_object_or_404(Evento, id=id)
    if request.method == 'POST':
        evento.titulo = request.POST.get('titulo')
        evento.descripcion = request.POST.get('descripcion')
        evento.fecha = request.POST.get('fecha')
        voluntarios_ids = request.POST.getlist('voluntarios')
        evento.save()
        if voluntarios_ids:
            evento.voluntarios.set(voluntarios_ids)
        messages.success(request, 'Evento actualizado exitosamente.')
        return redirect('lista_eventos')
    voluntarios = Voluntario.objects.all()
    return render(request, 'voluntarios/form_evento.html', {'evento': evento, 'voluntarios': voluntarios})

def eliminar_evento(request, id):
    evento = get_object_or_404(Evento, id=id)
    if request.method == 'POST':
        evento.delete()
        messages.success(request, 'Evento eliminado exitosamente.')
        return redirect('lista_eventos')
    return render(request, 'voluntarios/confirmar_eliminar.html', {
        'objeto': evento, 'tipo': 'evento', 'url_cancelar': 'lista_eventos'
    })
"""
    create_file('voluntarios/views.py', views_content)
    
    print("\n[9/12] Configurando URLs y Admin...")
    
    # urls.py de la app
    app_urls = """from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('voluntarios/', views.lista_voluntarios, name='lista_voluntarios'),
    path('voluntarios/crear/', views.crear_voluntario, name='crear_voluntario'),
    path('voluntarios/editar/<int:id>/', views.editar_voluntario, name='editar_voluntario'),
    path('voluntarios/eliminar/<int:id>/', views.eliminar_voluntario, name='eliminar_voluntario'),
    path('eventos/', views.lista_eventos, name='lista_eventos'),
    path('eventos/crear/', views.crear_evento, name='crear_evento'),
    path('eventos/editar/<int:id>/', views.editar_evento, name='editar_evento'),
    path('eventos/eliminar/<int:id>/', views.eliminar_evento, name='eliminar_evento'),
]
"""
    create_file('voluntarios/urls.py', app_urls)
    
    # urls.py del proyecto
    main_urls = """from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('voluntarios.urls')),
]
"""
    create_file('gestion_voluntariado/urls.py', main_urls)
    
    # admin.py
    admin_content = """from django.contrib import admin
from .models import Voluntario, Evento

@admin.register(Voluntario)
class VoluntarioAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'email', 'telefono', 'fecha_registro')
    search_fields = ('nombre', 'email')
    list_filter = ('fecha_registro',)

@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'fecha', 'contar_voluntarios')
    search_fields = ('titulo', 'descripcion')
    list_filter = ('fecha',)
    filter_horizontal = ('voluntarios',)
    
    def contar_voluntarios(self, obj):
        return obj.voluntarios.count()
    contar_voluntarios.short_description = 'Nº Voluntarios'
"""
    create_file('voluntarios/admin.py', admin_content)
    
    print("\n[10/12] Creando templates HTML...")
    
    # base.html
    base_html = """<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}Gestión de Voluntariado{% endblock %}</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.0/font/bootstrap-icons.css">
</head>
<body>
    <nav class="navbar navbar-expand-lg navbar-dark bg-primary mb-4">
        <div class="container">
            <a class="navbar-brand" href="{% url 'index' %}">
                <i class="bi bi-heart-fill"></i> Gestión Voluntariado
            </a>
            <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav">
                <span class="navbar-toggler-icon"></span>
            </button>
            <div class="collapse navbar-collapse" id="navbarNav">
                <ul class="navbar-nav ms-auto">
                    <li class="nav-item"><a class="nav-link" href="{% url 'index' %}">Inicio</a></li>
                    <li class="nav-item"><a class="nav-link" href="{% url 'lista_voluntarios' %}">Voluntarios</a></li>
                    <li class="nav-item"><a class="nav-link" href="{% url 'lista_eventos' %}">Eventos</a></li>
                    <li class="nav-item"><a class="nav-link" href="/admin/" target="_blank">Admin</a></li>
                </ul>
            </div>
        </div>
    </nav>
    <div class="container">
        {% if messages %}
            {% for message in messages %}
                <div class="alert alert-{{ message.tags }} alert-dismissible fade show" role="alert">
                    {{ message }}
                    <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
                </div>
            {% endfor %}
        {% endif %}
        {% block content %}{% endblock %}
    </div>
    <footer class="bg-light text-center text-muted py-3 mt-5 border-top">
        <div class="container"><p class="mb-0">&copy; 2024 Sistema de Gestión de Voluntariado</p></div>
    </footer>
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>"""
    create_file('voluntarios/templates/voluntarios/base.html', base_html)
    
    # index.html
    index_html = """{% extends 'voluntarios/base.html' %}
{% block content %}
<div class="row mb-4 text-center">
    <div class="col-12">
        <h1 class="display-4 fw-bold">Panel de Control</h1>
        <p class="lead text-muted">Bienvenido al sistema de gestión</p>
    </div>
</div>
<div class="row g-4 justify-content-center">
    <div class="col-md-5">
        <div class="card h-100 border-primary shadow-sm">
            <div class="card-body text-center p-5">
                <i class="bi bi-people-fill text-primary display-1 mb-3"></i>
                <h2 class="card-title">Voluntarios</h2>
                <p class="display-3 fw-bold my-3">{{ total_voluntarios }}</p>
                <div class="d-grid gap-2">
                    <a href="{% url 'lista_voluntarios' %}" class="btn btn-primary">Ver Lista</a>
                    <a href="{% url 'crear_voluntario' %}" class="btn btn-outline-primary">Registrar</a>
                </div>
            </div>
        </div>
    </div>
    <div class="col-md-5">
        <div class="card h-100 border-success shadow-sm">
            <div class="card-body text-center p-5">
                <i class="bi bi-calendar-event-fill text-success display-1 mb-3"></i>
                <h2 class="card-title">Eventos</h2>
                <p class="display-3 fw-bold my-3">{{ total_eventos }}</p>
                <div class="d-grid gap-2">
                    <a href="{% url 'lista_eventos' %}" class="btn btn-success">Ver Lista</a>
                    <a href="{% url 'crear_evento' %}" class="btn btn-outline-success">Crear</a>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}"""
    create_file('voluntarios/templates/voluntarios/index.html', index_html)
    
    # lista_voluntarios.html
    lista_vol_html = """{% extends 'voluntarios/base.html' %}
{% block content %}
<div class="d-flex justify-content-between align-items-center mb-4">
    <h2><i class="bi bi-people-fill text-primary"></i> Listado de Voluntarios</h2>
    <a href="{% url 'crear_voluntario' %}" class="btn btn-primary"><i class="bi bi-person-plus-fill"></i> Nuevo Voluntario</a>
</div>
<div class="card shadow-sm">
    <div class="card-body p-0">
        <div class="table-responsive">
            <table class="table table-hover mb-0">
                <thead class="table-light">
                    <tr><th>Nombre</th><th>Email</th><th>Teléfono</th><th>Registro</th><th>Eventos</th><th class="text-end">Acciones</th></tr>
                </thead>
                <tbody>
                    {% for v in voluntarios %}
                    <tr>
                        <td class="fw-bold">{{ v.nombre }}</td>
                        <td>{{ v.email }}</td>
                        <td>{{ v.telefono|default:"-" }}</td>
                        <td>{{ v.fecha_registro|date:"d M Y" }}</td>
                        <td><span class="badge bg-info rounded-pill">{{ v.eventos.count }}</span></td>
                        <td class="text-end">
                            <a href="{% url 'editar_voluntario' v.id %}" class="btn btn-sm btn-outline-warning" title="Editar"><i class="bi bi-pencil-fill"></i></a>
                            <a href="{% url 'eliminar_voluntario' v.id %}" class="btn btn-sm btn-outline-danger" title="Eliminar"><i class="bi bi-trash-fill"></i></a>
                        </td>
                    </tr>
                    {% empty %}
                    <tr><td colspan="6" class="text-center py-4 text-muted">No hay voluntarios registrados aún.</td></tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}"""
    create_file('voluntarios/templates/voluntarios/lista_voluntarios.html', lista_vol_html)
    
    # form_voluntario.html
    form_vol_html = """{% extends 'voluntarios/base.html' %}
{% block content %}
<div class="row justify-content-center">
    <div class="col-md-6">
        <div class="card shadow">
            <div class="card-header bg-primary text-white">
                <h4 class="mb-0">{% if voluntario %}Editar{% else %}Nuevo{% endif %} Voluntario</h4>
            </div>
            <div class="card-body p-4">
                <form method="POST">
                    {% csrf_token %}
                    <div class="mb-3">
                        <label class="form-label fw-bold">Nombre Completo</label>
                        <input type="text" class="form-control" name="nombre" value="{{ voluntario.nombre|default:'' }}" required placeholder="Ej: Juan Pérez">
                    </div>
                    <div class="mb-3">
                        <label class="form-label fw-bold">Correo Electrónico</label>
                        <input type="email" class="form-control" name="email" value="{{ voluntario.email|default:'' }}" required placeholder="ejemplo@correo.com">
                    </div>
                    <div class="mb-4">
                        <label class="form-label fw-bold">Teléfono</label>
                        <input type="text" class="form-control" name="telefono" value="{{ voluntario.telefono|default:'' }}" placeholder="+56 9 1234 5678">
                    </div>
                    <div class="d-grid gap-2">
                        <button type="submit" class="btn btn-primary btn-lg">Guardar Voluntario</button>
                        <a href="{% url 'lista_voluntarios' %}" class="btn btn-outline-secondary">Cancelar</a>
                    </div>
                </form>
            </div>
        </div>
    </div>
</div>
{% endblock %}"""
    create_file('voluntarios/templates/voluntarios/form_voluntario.html', form_vol_html)
    
    # lista_eventos.html
    lista_ev_html = """{% extends 'voluntarios/base.html' %}
{% block content %}
<div class="d-flex justify-content-between align-items-center mb-4">
    <h2><i class="bi bi-calendar-check-fill text-success"></i> Listado de Eventos</h2>
    <a href="{% url 'crear_evento' %}" class="btn btn-success"><i class="bi bi-plus-lg"></i> Nuevo Evento</a>
</div>
{% if eventos %}
<div class="row g-4">
    {% for e in eventos %}
    <div class="col-md-4">
        <div class="card h-100 shadow-sm border-0">
            <div class="card-header bg-success text-white fw-bold d-flex justify-content-between align-items-center">
                <span class="text-truncate">{{ e.titulo }}</span>
                <small class="badge bg-light text-success">{{ e.fecha|date:"d M" }}</small>
            </div>
            <div class="card-body">
                <p class="card-text text-muted">{{ e.descripcion|truncatechars:100 }}</p>
                <div class="d-flex align-items-center mb-3">
                    <i class="bi bi-people me-2"></i>
                    <strong>{{ e.voluntarios.count }}</strong> voluntarios asignados
                </div>
            </div>
            <div class="card-footer bg-white border-top-0 d-flex justify-content-between">
                <a href="{% url 'editar_evento' e.id %}" class="btn btn-sm btn-outline-warning w-100 me-2"><i class="bi bi-pencil"></i> Editar</a>
                <a href="{% url 'eliminar_evento' e.id %}" class="btn btn-sm btn-outline-danger w-100"><i class="bi bi-trash"></i> Eliminar</a>
            </div>
        </div>
    </div>
    {% endfor %}
</div>
{% else %}
<div class="alert alert-info text-center py-5">
    <h4>No hay eventos programados</h4>
    <p>Comienza creando el primer evento para asignar voluntarios.</p>
    <a href="{% url 'crear_evento' %}" class="btn btn-success mt-2">Crear Evento</a>
</div>
{% endif %}
{% endblock %}"""
    create_file('voluntarios/templates/voluntarios/lista_eventos.html', lista_ev_html)
    
    # form_evento.html
    form_ev_html = """{% extends 'voluntarios/base.html' %}
{% block content %}
<div class="row justify-content-center">
    <div class="col-md-8">
        <div class="card shadow">
            <div class="card-header bg-success text-white">
                <h4 class="mb-0">{% if evento %}Editar{% else %}Nuevo{% endif %} Evento</h4>
            </div>
            <div class="card-body p-4">
                <form method="POST">
                    {% csrf_token %}
                    <div class="mb-3">
                        <label class="form-label fw-bold">Título del Evento</label>
                        <input type="text" class="form-control" name="titulo" value="{{ evento.titulo|default:'' }}" required>
                    </div>
                    <div class="mb-3">
                        <label class="form-label fw-bold">Fecha</label>
                        <input type="date" class="form-control" name="fecha" value="{{ evento.fecha|date:'Y-m-d'|default:'' }}" required>
                    </div>
                    <div class="mb-3">
                        <label class="form-label fw-bold">Descripción</label>
                        <textarea class="form-control" name="descripcion" rows="3" required>{{ evento.descripcion|default:'' }}</textarea>
                    </div>
                    <div class="mb-4">
                        <label class="form-label fw-bold d-flex justify-content-between">
                            <span>Asignar Voluntarios</span>
                            <span class="badge bg-secondary">{{ voluntarios|length }} disponibles</span>
                        </label>
                        <div class="card bg-light border-0">
                            <div class="card-body" style="max-height: 200px; overflow-y: auto;">
                                {% for v in voluntarios %}
                                <div class="form-check">
                                    <input class="form-check-input" type="checkbox" name="voluntarios" value="{{ v.id }}" 
                                           id="v{{ v.id }}" {% if evento and v in evento.voluntarios.all %}checked{% endif %}>
                                    <label class="form-check-label" for="v{{ v.id }}">
                                        {{ v.nombre }} <small class="text-muted">({{ v.email }})</small>
                                    </label>
                                </div>
                                {% empty %}
                                <p class="text-muted text-center mb-0">No hay voluntarios registrados. <a href="{% url 'crear_voluntario' %}">Crea uno aquí</a>.</p>
                                {% endfor %}
                            </div>
                        </div>
                    </div>
                    <div class="d-grid gap-2 d-md-flex justify-content-md-end">
                        <a href="{% url 'lista_eventos' %}" class="btn btn-secondary px-4">Cancelar</a>
                        <button type="submit" class="btn btn-success px-4">Guardar Evento</button>
                    </div>
                </form>
            </div>
        </div>
    </div>
</div>
{% endblock %}"""
    create_file('voluntarios/templates/voluntarios/form_evento.html', form_ev_html)
    
    # confirmar_eliminar.html
    confirmar_html = """{% extends 'voluntarios/base.html' %}
{% block content %}
<div class="row justify-content-center mt-5">
    <div class="col-md-6">
        <div class="card border-danger shadow">
            <div class="card-header bg-danger text-white">
                <h4 class="mb-0"><i class="bi bi-exclamation-triangle-fill"></i> Confirmar Eliminación</h4>
            </div>
            <div class="card-body text-center p-5">
                <h5 class="card-title mb-4">¿Estás seguro de eliminar este {{ tipo }}?</h5>
                <p class="display-6 mb-4 text-danger">"{{ objeto }}"</p>
                <p class="text-muted">Esta acción es irreversible y se perderán los datos asociados.</p>
                
                <form method="POST" class="d-flex justify-content-center gap-3 mt-4">
                    {% csrf_token %}
                    <a href="{% url url_cancelar %}" class="btn btn-secondary btn-lg px-4">Cancelar</a>
                    <button type="submit" class="btn btn-danger btn-lg px-4">Sí, Eliminar</button>
                </form>
            </div>
        </div>
    </div>
</div>
{% endblock %}"""
    create_file('voluntarios/templates/voluntarios/confirmar_eliminar.html', confirmar_html)
    
    print("\n[11/12] Creando archivos de configuración extra (.gitignore y requirements.txt)...")
    
    # .gitignore
    gitignore = """__pycache__/
*.py[cod]
*.so
.Python
venv/
env/
*.log
db.sqlite3
.vscode/
.idea/
.DS_Store
"""
    create_file('.gitignore', gitignore)
    
    # requirements.txt - PARTE FALTANTE
    requirements = """Django>=4.2
"""
    create_file('requirements.txt', requirements)

    # 12. Finalizar configuración: Migraciones
    print("\n[12/12] Inicializando base de datos (Migraciones)...")
    
    # Ejecutar makemigrations y migrate
    run_command([python_venv, 'manage.py', 'makemigrations', 'voluntarios'])
    run_command([python_venv, 'manage.py', 'migrate'])
    
    # Mensaje final de éxito
    print("\n" + "=" * 70)
    print("¡INSTALACIÓN COMPLETADA EXITOSAMENTE! 🎉")
    print("=" * 70)
    
    print("\nPARA EJECUTAR EL PROYECTO:")
    if is_windows:
        print("1. Activa el entorno virtual:  venv\\Scripts\\activate")
    else:
        print("1. Activa el entorno virtual:  source venv/bin/activate")
        
    print("2. Ejecuta el servidor:        python manage.py runserver")
    print("3. Abre en tu navegador:       http://127.0.0.1:8000")
    
    print("\nPARA ACCEDER AL PANEL DE ADMINISTRACIÓN:")
    print("1. Crea un superusuario:       python manage.py createsuperuser")
    print("2. Accede en el navegador:     http://127.0.0.1:8000/admin")
    print("=" * 70)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nOperación cancelada por el usuario.")
    except Exception as e:
        print(f"\n\nOcurrió un error inesperado: {e}")