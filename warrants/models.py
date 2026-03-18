from django.db import models

from empresas.models import EmpresaScopedModel


class WarrantBase(EmpresaScopedModel):
    codigo = models.CharField(max_length=50, unique=True)

    class Meta:
        abstract = True
