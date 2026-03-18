from django.db import models

from empresas.models import EmpresaScopedModel


class ReporteBase(EmpresaScopedModel):
    nombre = models.CharField(max_length=100)

    class Meta:
        abstract = True
