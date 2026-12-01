from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .api_views import TareaViewSet
from . import views

router = DefaultRouter()
router.register("tareas", TareaViewSet, basename="api-tareas")

urlpatterns = [
    path("", views.listar_tareas, name="listar"),
    path("tareas/nueva/", views.crear_tarea, name="crear"),
    path("api/", include(router.urls)),
]
