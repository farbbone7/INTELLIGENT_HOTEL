from django.contrib import messages
from django.shortcuts import redirect, render
from .models import Tarea

def listar_tareas(request):
    tareas = Tarea.objects.all()
    return render(request, "tareas/listar.html", {"tareas": tareas})

def crear_tarea(request):
    if request.method == "POST":
        descripcion = request.POST.get("descripcion", "").strip()
        if not descripcion:
            messages.error(request, "La descripción no puede estar vacía.")
            return render(request, "tareas/crear.html", {"descripcion": descripcion})
        Tarea.objects.create(descripcion=descripcion)
        messages.success(request, "La tarea se guardó correctamente.")
        return redirect("listar")
    return render(request, "tareas/crear.html")
