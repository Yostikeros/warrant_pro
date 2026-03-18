from django.test import TestCase
from django.urls import reverse


class CoreViewsTests(TestCase):
    def test_healthcheck_returns_ok(self):
        response = self.client.get(reverse("core:healthcheck"))
        self.assertEqual(response.status_code, 200)
