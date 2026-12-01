from django.contrib import admin
from .models import Tarea

@admin.register(Tarea)
class TareaAdmin(admin.ModelAdmin):
    list_display = ("id", "descripcion", "estado", "fecha_creacion")
    list_filter = ("estado", "fecha_creacion")
    search_fields = ("descripcion",)
    readonly_fields = ("fecha_creacion",)
