from django.test import TestCase
from core.models import Client


class ClientModelTest(TestCase):
    def test_client_creation_with_contact_phone(self):
        client = Client.objects.create(
            name="Acme Corp",
            contact_email="contact@acme.com",
            contact_phone="123-456-7890"
        )
        self.assertEqual(client.name, "Acme Corp")
        self.assertEqual(client.contact_email, "contact@acme.com")
        self.assertEqual(client.contact_phone, "123-456-7890")
        self.assertIsNotNone(client.created_at)
        self.assertIsNotNone(client.updated_at)
