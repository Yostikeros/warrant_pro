import uuid

from django.db import models

from core.models import TimeStampedModel


class Empresa(TimeStampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nombre = models.CharField(max_length=150)
    slug = models.SlugField(
        max_length=160,
        unique=True,
        help_text="Identificador unico para URLs y segmentacion multiempresa.",
    )
    razon_social = models.CharField(max_length=200, blank=True)
    ruc = models.CharField(max_length=20, unique=True, blank=True, null=True)
    correo = models.EmailField(blank=True)
    telefono = models.CharField(max_length=30, blank=True)
    activa = models.BooleanField(default=True)

    class Meta:
        verbose_name = "empresa"
        verbose_name_plural = "empresas"
        ordering = ("nombre",)

    def __str__(self) -> str:
        return self.nombre


class EmpresaScopedModel(TimeStampedModel):
    empresa = models.ForeignKey(
        "empresas.Empresa",
        on_delete=models.PROTECT,
        related_name="%(class)ss",
        db_index=True,
    )

    class Meta:
        abstract = True
