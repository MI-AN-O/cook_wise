from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class AuthTests(TestCase):
    def signup(self, email="amina@example.com"):
        return self.client.post(reverse("signup"), {
            "username": "amina",
            "email": email,
            "password1": "Sup3r-secret-pass",
            "password2": "Sup3r-secret-pass",
        })

    def test_signup_creates_user_and_logs_in(self):
        self.signup()
        self.assertTrue(User.objects.filter(username="amina").exists())
        self.assertIn("_auth_user_id", self.client.session)

    def test_email_must_be_unique(self):
        User.objects.create_user("existing", email="amina@example.com", password="x")
        response = self.signup()
        self.assertContains(response, "An account with this email already exists.")

    def test_login_and_logout(self):
        User.objects.create_user("amina", password="Sup3r-secret-pass")
        self.client.post(reverse("login"), {"username": "amina", "password": "Sup3r-secret-pass"})
        self.assertIn("_auth_user_id", self.client.session)
        self.client.post(reverse("logout"))
        self.assertNotIn("_auth_user_id", self.client.session)
