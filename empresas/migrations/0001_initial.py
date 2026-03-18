import uuid

from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Empresa",
            fields=[
                (
                    "created_at",
                    models.DateTimeField(auto_now_add=True),
                ),
                (
                    "updated_at",
                    models.DateTimeField(auto_now=True),
                ),
                (
                    "id",
                    models.UUIDField(
                        default=uuid.uuid4,
                        editable=False,
                        primary_key=True,
                        serialize=False,
                    ),
                ),
                ("nombre", models.CharField(max_length=150)),
                (
                    "slug",
                    models.SlugField(
                        help_text="Identificador unico para URLs y segmentacion multiempresa.",
                        max_length=160,
                        unique=True,
                    ),
                ),
                ("razon_social", models.CharField(blank=True, max_length=200)),
                (
                    "ruc",
                    models.CharField(blank=True, max_length=20, null=True, unique=True),
                ),
                ("correo", models.EmailField(blank=True, max_length=254)),
                ("telefono", models.CharField(blank=True, max_length=30)),
                ("activa", models.BooleanField(default=True)),
            ],
            options={
                "verbose_name": "empresa",
                "verbose_name_plural": "empresas",
                "ordering": ("nombre",),
            },
        ),
    ]
