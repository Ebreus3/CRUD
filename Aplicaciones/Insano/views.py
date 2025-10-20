from django.shortcuts import render, redirect
from .models import Curso_insano
from django.contrib import messages

# Create your views here.

def home(request):
    cursos=Curso_insano.objects.all()
    messages.success(request, 'Listado de cursos insanos.')
    return render(request, "gestioncursosinsanos.html",{"cursos":cursos})

def registrarCurso_insano(request):
    codigo=request.POST['txtCodigo']
    nombre=request.POST['txtNombre']
    creditos=request.POST['numCreditos']

    curso=Curso_insano.objects.create(codigo=codigo,nombre=nombre,creditos=creditos)
    messages.success(request, 'Curso insano registrado exitosamente.')
    return redirect('/')

def eliminarCurso_insano(request, codigo):
    curso = Curso_insano.objects.get(codigo=codigo)
    curso.delete()
    messages.success(request, 'Curso insano eliminado exitosamente.')
    return redirect('/')

def edicionCurso_insano(request, codigo):
    curso = Curso_insano.objects.get(codigo=codigo)
    return render(request, "edicionCursoinsano.html", {"curso": curso})

def editarCurso_insano(request):
    codigo=request.POST['txtCodigo']
    nombre=request.POST['txtNombre']
    creditos=request.POST['numCreditos']

    curso = Curso_insano.objects.get(codigo=codigo)
    curso.nombre = nombre
    curso.creditos = creditos
    curso.save()
    messages.success(request, 'Curso insano editado exitosamente.')
    return redirect('/')