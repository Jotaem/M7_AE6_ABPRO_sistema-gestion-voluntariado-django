from django.urls import path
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
