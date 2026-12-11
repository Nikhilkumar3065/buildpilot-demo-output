from django.db import IntegrityError
from django.test import TestCase

from .models import Client, Project


class ClientModelTests(TestCase):

    def test_client_creation(self):
        client = Client.objects.create(
            name="Test Client",
            email="client@example.com",
            contact_phone="+1-555-0199",
        )

        client.refresh_from_db()

        self.assertEqual(client.name, "Test Client")
        self.assertEqual(client.email, "client@example.com")
        self.assertEqual(client.contact_phone, "+1-555-0199")
        self.assertIsNotNone(client.created_at)
        self.assertIsNotNone(client.updated_at)

    def test_client_string_representation(self):
        client = Client(name="Test Client")

        self.assertEqual(str(client), "Test Client")


class ProjectModelTests(TestCase):

    def test_project_creation_and_client_relationship(self):
        client = Client.objects.create(name="Test Client")

        project = Project.objects.create(
            client=client,
            name="Test Project",
            keywords="website,design",
        )

        project.refresh_from_db()

        self.assertEqual(project.client, client)
        self.assertEqual(project.status, "active")
        self.assertEqual(project.keywords, "website,design")
        self.assertIn(project, client.projects.all())

    def test_project_invalid_status_rejected_at_database_level(self):
        client = Client.objects.create(name="Test Client")

        # Directly attempt to create or update with an invalid status to test database-level enforcement
        project = Project(
            client=client,
            name="Invalid Project Status",
            status="invalid_status",
        )

        with self.assertRaises(IntegrityError):
            project.save()

    def test_project_string_representation(self):
        project = Project(name="Test Project")

        self.assertEqual(str(project), "Test Project")
