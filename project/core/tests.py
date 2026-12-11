from django.test import TestCase
from django.urls import reverse
from .models import Client, Project


class ProjectViewTests(TestCase):

    def setUp(self):
        self.client_obj = Client.objects.create(name="Acme Corp", email="contact@acme.com")
        self.project = Project.objects.create(
            client=self.client_obj,
            name="Alpha Portal",
            description="Enterprise client portal",
            keywords="django,python,web",
            status="active"
        )

    def test_project_list_view(self):
        response = self.client.get(reverse('project-list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'core/project_list.html')
        self.assertContains(response, "Alpha Portal")
        self.assertContains(response, "Acme Corp")
        self.assertContains(response, "django")

    def test_project_detail_view(self):
        response = self.client.get(reverse('project-detail', args=[self.project.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'core/project_detail.html')
        self.assertContains(response, "Alpha Portal")
        self.assertContains(response, "Enterprise client portal")
        self.assertContains(response, "python")

    def test_project_create_view_get(self):
        response = self.client.get(reverse('project-create'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'core/project_form.html')
        self.assertContains(response, "keywords")

    def test_project_create_view_post(self):
        response = self.client.post(reverse('project-create'), {
            'client': self.client_obj.pk,
            'name': 'Beta Dashboard',
            'description': 'Analytics dashboard',
            'keywords': 'react,analytics,dashboard',
            'status': 'active'
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Project.objects.count(), 2)
        
        new_project = Project.objects.get(name='Beta Dashboard')
        self.assertEqual(new_project.keywords, 'react,analytics,dashboard')
        self.assertEqual(new_project.client, self.client_obj)

    def test_project_update_view_get(self):
        response = self.client.get(reverse('project-update', args=[self.project.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'core/project_form.html')
        self.assertContains(response, "Alpha Portal")
        self.assertContains(response, "django,python,web")

    def test_project_update_view_post(self):
        response = self.client.post(reverse('project-update', args=[self.project.pk]), {
            'client': self.client_obj.pk,
            'name': 'Alpha Portal Updated',
            'description': 'Updated description',
            'keywords': 'python,django,updated',
            'status': 'completed'
        })
        self.assertEqual(response.status_code, 302)
        
        self.project.refresh_from_db()
        self.assertEqual(self.project.name, 'Alpha Portal Updated')
        self.assertEqual(self.project.keywords, 'python,django,updated')
        self.assertEqual(self.project.status, 'completed')
