from django.shortcuts import render, redirect, get_object_or_404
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
