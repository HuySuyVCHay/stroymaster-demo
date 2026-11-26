from unittest.mock import patch

from django.core.management import call_command
from django.test import TestCase

from .models import Lead, Service


class SiteTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_demo", verbosity=0)

    def test_pages_open(self):
        for url in ["/", "/services/", "/portfolio/", "/contacts/", "/portfolio/1/"]:
            self.assertEqual(self.client.get(url).status_code, 200, url)

    def test_home_shows_content(self):
        html = self.client.get("/").content.decode()
        self.assertIn("СтройМастер", html)
        self.assertIn("Ремонт квартир под ключ", html)
        self.assertIn("Дилноза", html)

    @patch("site_app.views.notify_new_lead")
    def test_lead_is_saved_and_notified(self, notify):
        service = Service.objects.first()
        response = self.client.post("/", {"name": "Алишер", "phone": "+998 90 111 22 33", "service": service.pk, "message": "Квартира 60 м²"})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Lead.objects.count(), 1)
        notify.assert_called_once()

    def test_lead_rejects_short_phone(self):
        response = self.client.post("/contacts/", {"name": "Алишер", "phone": "123"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Lead.objects.count(), 0)
        self.assertIn("Укажите номер телефона полностью", response.content.decode())

    def test_hidden_project_returns_404(self):
        from .models import Project
        project = Project.objects.first()
        project.is_active = False
        project.save()
        self.assertEqual(self.client.get(f"/portfolio/{project.pk}/").status_code, 404)
