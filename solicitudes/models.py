from django.db import models

from empresas.models import EmpresaScopedModel


class SolicitudBase(EmpresaScopedModel):
    referencia = models.CharField(max_length=50, unique=True)

    class Meta:
        abstract = True
