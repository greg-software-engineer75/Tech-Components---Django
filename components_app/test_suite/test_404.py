from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from components_app.models import Component

class Template404TestCase(TestCase):

    def setUp(self):
        self.client_Test = User.objects.create_user(username = "testuser", password= "senha123")

    def test_404_template_clientLogged_on_a_specific_route(self):
        self.client.force_login(self.client_Test)
        response = self.client.get(reverse("components:edit_component", args=[100000]))
        self.assertEqual(response.status_code, 404)
        self.assertTemplateUsed(response, "404.html")

    def test_404_template_clientLogged_on_a_specific_route(self):
        self.client.force_login(self.client_Test)
        response = self.client.post(reverse("components:delete_component", args=[100000]))
        self.assertEqual(response.status_code, 404)
        self.assertTemplateUsed(response, "404.html")

    def test_404_template_clientNotLogged_on_a_nonexistent_route(self):
        response = self.client.get("/nonexistent_route/")
        self.assertEqual(response.status_code, 404)
        self.assertTemplateUsed(response, "404.html")