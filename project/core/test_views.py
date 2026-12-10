from django.test import TestCase
from django.urls import reverse
from .models import Client


class ClientViewTests(TestCase):

    def setUp(self):
        self.client_obj = Client.objects.create(
            name="Acme Corp",
            email="contact@acme.com",
            contact_phone="+1-800-555-1212"
        )

    def test_client_list_view(self):
        response = self.client.get(reverse('core:client_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Acme Corp")
        self.assertContains(response, "+1-800-555-1212")
        self.assertTemplateUsed(response, 'core/client_list.html')

    def test_client_detail_view(self):
        response = self.client.get(reverse('core:client_detail', args=[self.client_obj.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Acme Corp")
        self.assertContains(response, "contact@acme.com")
        self.assertContains(response, "+1-800-555-1212")
        self.assertTemplateUsed(response, 'core/client_detail.html')

    def test_client_create_view_get(self):
        response = self.client.get(reverse('core:client_create'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'core/client_form.html')

    def test_client_create_view_post(self):
        response = self.client.post(reverse('core:client_create'), {
            'name': 'Globex Corporation',
            'email': 'info@globex.com',
            'contact_phone': '+1-800-555-9999'
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Client.objects.count(), 2)
        new_client = Client.objects.get(name='Globex Corporation')
        self.assertEqual(new_client.contact_phone, '+1-800-555-9999')

    def test_client_update_view_get(self):
        response = self.client.get(reverse('core:client_update', args=[self.client_obj.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'core/client_form.html')
        self.assertContains(response, "+1-800-555-1212")

    def test_client_update_view_post(self):
        response = self.client.post(reverse('core:client_update', args=[self.client_obj.pk]), {
            'name': 'Acme Corp Updated',
            'email': 'newcontact@acme.com',
            'contact_phone': '+1-800-555-0000'
        })
        self.assertEqual(response.status_code, 302)
        self.client_obj.refresh_from_db()
        self.assertEqual(self.client_obj.name, 'Acme Corp Updated')
        self.assertEqual(self.client_obj.contact_phone, '+1-800-555-0000')
