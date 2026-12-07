from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User

class AuthenticationAndStaffAccessTests(TestCase):
    def setUp(self):
        self.regular_user = User.objects.create_user(username='regular', password='password123', is_staff=False)
        self.staff_user = User.objects.create_user(username='staff', password='password123', is_staff=True)
        self.dashboard_url = reverse('dashboard')
        self.login_url = reverse('login')

    def test_dashboard_redirects_unauthenticated_user(self):
        response = self.client.get(self.dashboard_url)
        self.assertRedirects(response, f"{self.login_url}?next={self.dashboard_url}")

    def test_dashboard_rejects_non_staff_user(self):
        self.client.login(username='regular', password='password123')
        response = self.client.get(self.dashboard_url)
        # user_passes_test with default test_func redirects or returns 403/login depending on setup.
        # Since staff_required uses user_passes_test, let's see how it behaves or test login view.
        self.assertIn(response.status_code, [302, 403])

    def test_dashboard_allows_staff_user(self):
        self.client.login(username='staff', password='password123')
        response = self.client.get(self.dashboard_url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'core/dashboard.html')

    def test_login_page_renders(self):
        response = self.client.get(self.login_url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'core/login.html')
