from django.test import TestCase

from .models import Empresa


class EmpresaModelTests(TestCase):
    def test_str_returns_nombre(self):
        empresa = Empresa(nombre="Acme", slug="acme")
        self.assertEqual(str(empresa), "Acme")
