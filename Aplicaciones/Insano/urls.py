from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('registrar_curso_insano/', views.registrarCurso_insano),
    path('edicionCurso/<codigo>/', views.edicionCurso_insano),
    path('editarCurso/', views.editarCurso_insano),
    path('eliminarCurso/<codigo>/', views.eliminarCurso_insano)
]