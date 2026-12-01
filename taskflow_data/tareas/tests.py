from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Tarea

class TareaWebTests(TestCase):
    def test_listado_carga(self):
        response = self.client.get(reverse("listar"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "tareas/listar.html")

    def test_crear_tarea_persiste_en_bd(self):
        response = self.client.post(reverse("crear"), {"descripcion": "Preparar informe"})
        self.assertRedirects(response, reverse("listar"))
        self.assertTrue(Tarea.objects.filter(descripcion="Preparar informe").exists())

    def test_no_permite_descripcion_vacia(self):
        response = self.client.post(reverse("crear"), {"descripcion": "   "})
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Tarea.objects.exists())

class TareaAPITests(APITestCase):
    def test_listar_tareas(self):
        Tarea.objects.create(descripcion="Tarea API")
        response = self.client.get("/api/tareas/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_crear_tarea(self):
        response = self.client.post(
            "/api/tareas/",
            {"descripcion": "Crear desde API", "estado": "pendiente"},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(Tarea.objects.filter(descripcion="Crear desde API").exists())

    def test_consultar_actualizar_y_eliminar(self):
        tarea = Tarea.objects.create(descripcion="Tarea para CRUD")
        detalle = f"/api/tareas/{tarea.id}/"

        consulta = self.client.get(detalle)
        self.assertEqual(consulta.status_code, status.HTTP_200_OK)

        actualizacion = self.client.patch(detalle, {"estado": "completada"}, format="json")
        self.assertEqual(actualizacion.status_code, status.HTTP_200_OK)
        tarea.refresh_from_db()
        self.assertEqual(tarea.estado, "completada")

        eliminacion = self.client.delete(detalle)
        self.assertEqual(eliminacion.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Tarea.objects.filter(id=tarea.id).exists())
