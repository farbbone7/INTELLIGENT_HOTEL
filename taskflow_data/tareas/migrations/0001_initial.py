from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Tarea",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("descripcion", models.CharField(max_length=255)),
                ("estado", models.CharField(choices=[("pendiente", "Pendiente"), ("en_progreso", "En progreso"), ("completada", "Completada")], default="pendiente", max_length=20)),
                ("fecha_creacion", models.DateTimeField(auto_now_add=True)),
            ],
            options={"verbose_name": "Tarea", "verbose_name_plural": "Tareas", "ordering": ["-fecha_creacion"]},
        ),
    ]
